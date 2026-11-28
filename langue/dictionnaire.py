"""Définitions, synonymes et hyperonymes tirés du Wiktionnaire (extraction JSON de kaikki.org, CC BY-SA).

  python -m langue.dictionnaire            construit l'index à partir du fichier téléchargé
  python -m langue.dictionnaire site       affiche l'entrée d'un mot

Le fichier complet (langue/data/externe/wiktionnaire-fr.jsonl.gz, ~400 Mo) n'est pas versionné. L'index
(langue/data/externe/dictionnaire.json) ne garde que les mots utiles au projet : mots manquants, composés,
racines, et les synonymes et hyperonymes qu'ils citent.
"""
import csv
import gzip
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(ICI, "data", "externe", "wiktionnaire-fr.jsonl.gz")
INDEX = os.path.join(ICI, "data", "externe", "dictionnaire.json")
POS = {"nom": ("noun",), "verbe": ("verb",), "qualité": ("adj", "adv"), "outil": ("prep", "conj", "adv", "pron")}
# sens à laisser de côté : vieillis, rares, régionaux, très spécialisés
ECARTER = re.compile(r"vieilli|désuet|archaïsme|rare|régional|argot|populaire|familier|vulgaire|péjoratif",
                     re.I)
_INDEX = None


def mots_utiles():
    from langue.lexique import COMPOSES, RACINES
    out = set(COMPOSES) | {i["fr"] for i in RACINES.values()}
    p = os.path.join(ICI, "data", "propositions.csv")
    if os.path.exists(p):
        with open(p, encoding="utf-8-sig") as f:
            out |= {l["mot"] for l in csv.DictReader(f)}
    return {m.lower() for m in out}


def nettoyer(gloss):
    gloss = re.sub(r"\s+", " ", gloss).strip()
    return gloss[:300]


def construire():
    utiles = mots_utiles()
    index, inverse = {}, {}
    with gzip.open(SOURCE, "rt", encoding="utf-8") as f:
        for ligne in f:
            e = json.loads(ligne)
            mot = e.get("word", "").lower()
            if e.get("lang_code") != "fr" or mot not in utiles:
                continue
            sens = []
            for s in e.get("senses", []):
                tags = " ".join(s.get("raw_tags", []) + s.get("tags", []))
                for g in s.get("glosses", [])[:1]:
                    if g and not ECARTER.search(tags):
                        sens.append(nettoyer(g))
            liens = lambda cle: [x["word"] for x in e.get(cle, []) if " " not in x.get("word", " ")]
            syn = liens("synonyms") + [x["word"] for s in e.get("senses", []) for x in s.get("synonyms", [])
                                       if " " not in x.get("word", " ")]
            hyp = liens("hypernyms") + [x["word"] for s in e.get("senses", []) for x in s.get("hypernyms", [])
                                        if " " not in x.get("word", " ")]
            ent = index.setdefault(mot, {})
            d = ent.setdefault(e.get("pos", "?"), {"sens": [], "synonymes": [], "hyperonymes": []})
            for x in sens:
                if x not in d["sens"] and len(d["sens"]) < 8:
                    d["sens"].append(x)
            d["synonymes"] += [x for x in dict.fromkeys(syn) if x not in d["synonymes"]][:12]
            d["hyperonymes"] += [x for x in dict.fromkeys(hyp) if x not in d["hyperonymes"]][:8]
            # étymologie interne au français : « Dérivé de chasser, avec le suffixe -eur », « Formé à partir de
            # blanc », « Composé de long et de temps » ; les emprunts (« Du latin… ») ne servent pas
            texte = " ".join(e.get("etymology_texts", []))
            m_ = ETYMO.match(texte)
            if m_ and not d.get("etymologie"):
                bases = [x[0] for x in (e.get("etymology_links") or [])
                         if isinstance(x, list) and len(x) == 2 and ("#fr" in x[1] or "#" not in x[1])
                         and not x[0].startswith("-") and not x[0].endswith("-") and " " not in x[0]]
                d["etymologie"] = {"type": "composé" if m_.group(1).lower().startswith("composé") else "dérivé",
                                   "bases": bases[:3], "suffixe": (re.findall(r"suffixe (-\w+)", texte) or [""])[0]}
            # relation inverse : les mots apparentés et dérivés que cite l'entrée (pluie → pleuvoir)
            for cle in ("derived", "related"):
                for x in e.get(cle, []):
                    w = x.get("word", "").lower()
                    if w in utiles and w != mot:
                        inverse.setdefault(w, [])
                        if mot not in inverse[w]:
                            inverse[w].append(mot)
    for w, bases in inverse.items():
        index.setdefault(w, {})["_apparente_a"] = bases[:6]
    with open(INDEX, "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False)
    return index


ETYMO = re.compile(r"\s*(Dérivé d[eu']|Formé à partir d[eu']|Composé d[eu']|Déverbal d[eu']|Dénominal d[eu'])", re.I)


def etymologie(mot, cl):
    """{type: dérivé|composé, bases: [...], suffixe} si le mot est formé en français, sinon None."""
    e = entree(mot, cl)
    return e.get("etymologie") if e else None


def apparentes(mot):
    """Les mots dont l'entrée cite celui-ci comme dérivé ou apparenté (pleuvoir → pluie)."""
    return index().get(mot.lower(), {}).get("_apparente_a", [])


def index():
    global _INDEX
    if _INDEX is None:
        try:
            with open(INDEX, encoding="utf-8") as f:
                _INDEX = json.load(f)
        except FileNotFoundError:
            _INDEX = {}
    return _INDEX


def entree(mot, cl):
    e = index().get(mot.lower(), {})
    for pos in POS.get(cl, ()):
        if pos in e and e[pos]["sens"]:
            return e[pos]
    return None


def definition(mot, cl, n=1):
    """Le premier sens courant du mot dans sa classe (ou les n premiers, séparés par « ; »)."""
    e = entree(mot, cl)
    return "; ".join(e["sens"][:n]) if e else ""


def sens(mot, cl):
    e = entree(mot, cl)
    return e["sens"] if e else []


def liens(mot, cl):
    """Hyperonymes d'abord (ils donnent la tête), puis synonymes."""
    e = entree(mot, cl)
    return (e["hyperonymes"] + e["synonymes"]) if e else []


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(ICI))
    if len(sys.argv) > 1:
        print(json.dumps(index().get(sys.argv[1].lower(), {}), ensure_ascii=False, indent=1))
    else:
        i = construire()
        print(f"{len(i)} mots indexés -> {INDEX}")
