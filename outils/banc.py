"""Banc d'essai des méthodes de composition, sans relecture humaine.

  py -3.13 outils/banc.py [--n 80] [--lectures]

On prend des mots dont la composition est déjà validée dans le lexique, on la cache (le mot est retiré des
candidats et des comptages), et on regarde si la méthode la retrouve :
  - rappel : les bonnes racines sont-elles parmi les candidats ?
  - top 1 / top 3 / top 10 : à quel rang le reranker classe-t-il la bonne réponse ?
Le score est sévère : une seule réponse compte comme juste (« jeune + homme » pour « garçon » compte faux).
Il sert à COMPARER des méthodes entre elles.

Caches : langue/data/externe/banc_definitions.json (définitions LLM), banc_lectures.json (phrases du 7B).
"""
import argparse
import json
import os
import random
import sys
import time

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
sys.path.insert(0, os.path.join(RACINE, "outils"))
from langue.lexique import COMPOSES, RACINES, norm  # noqa: E402
from langue import dictionnaire as dico  # noqa: E402
import composeur as C  # noqa: E402

EXT = os.path.join(RACINE, "langue", "data", "externe")
CACHE_DEF = os.path.join(EXT, "banc_definitions.json")
CACHE_LECT = os.path.join(EXT, "banc_lectures.json")
ANCIEN_CACHE = os.path.join(RACINE, "langue", "data", "definitions.json")


def charger(p, defaut):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return defaut


def echantillon(n, graine=0):
    """3/4 compositions à 2 racines, 1/4 synonymes, parmi les mots validés."""
    vocab = C.nlp_fr().vocab
    deux, un = [], []
    for m, c in COMPOSES.items():
        if " " in m or not vocab[m].has_vector or not all(p in RACINES for p in c["parties"]):
            continue
        fr = [RACINES[p]["fr"] for p in c["parties"]]
        if fr[0] == m:
            continue
        (deux if len(fr) == 2 else un if len(fr) == 1 else []).append((m, c["classe"], fr))
    rng = random.Random(graine)
    rng.shuffle(deux)
    rng.shuffle(un)
    return deux[:n * 3 // 4] + un[:n - n * 3 // 4]


def definitions_llm(mots, modele):
    cache = charger(CACHE_DEF, {}) or charger(ANCIEN_CACHE, {})
    manque = [{"mot": m, "classe": cl} for m, cl, _ in mots if m not in cache]
    schema = {"type": "object", "properties": {"mots": {"type": "array", "items": {"type": "object",
              "properties": {"mot": {"type": "string"}, "definition": {"type": "string"}},
              "required": ["mot", "definition"]}}}, "required": ["mots"]}
    for i in range(0, len(manque), 10):
        lot = manque[i:i + 10]
        demande = ("Pour chaque mot, donne une définition très simple, comme dans un dictionnaire pour enfants, "
                   "en une phrase courte avec des mots de tous les jours. Prends le sens le plus courant.\n" +
                   "\n".join(f"- {l['mot']} ({l['classe']})" for l in lot))
        rep = C.llm(demande, schema, modele)["mots"]
        d = {norm(r.get("mot", "")): r.get("definition", "") for r in rep}
        for l in lot:
            cache[l["mot"]] = d.get(norm(l["mot"]), "")
        json.dump(cache, open(CACHE_DEF, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    return cache


def mesurer(essais, rangs):
    n = len(rangs)
    return {k: sum(1 for r in rangs if r and r <= k) / n for k in (1, 3, 10)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=80)
    ap.add_argument("--modele-def", default="qwen2.5:14b")
    ap.add_argument("--modele-lect", default="qwen2.5:7b")
    ap.add_argument("--lectures", action="store_true", help="étape 4 : phrases du 7B (plus lent)")
    ap.add_argument("--top-lect", type=int, default=15, help="options préclassées envoyées au 7B")
    ap.add_argument("--detail", action="store_true")
    a = ap.parse_args()
    os.makedirs(EXT, exist_ok=True)
    mots = echantillon(a.n)
    print(f"{len(mots)} mots validés ({sum(len(f) == 2 for _, _, f in mots)} compositions, "
          f"{sum(len(f) == 1 for _, _, f in mots)} synonymes)", flush=True)
    d_llm = definitions_llm(mots, a.modele_def)
    C.decharger(a.modele_def)
    avec_dico = bool(dico.index())
    if not avec_dico:
        print("  (pas d'index du Wiktionnaire : python -m langue.dictionnaire)")
    vec = C.Vecteurs()

    essais = []
    for m, cl, fr in mots:
        tete, prec = C.roles(exclure=m)
        d_w = C.choisir_sens(d_llm.get(m, ""), dico.sens(m, cl)) if avec_dico else ""
        liens = [l for l in dico.liens(m, cl) if norm(l) != m] if avec_dico else []
        essais.append(dict(m=m, cl=cl, gold="+".join(fr), fr=fr, d_llm=d_llm.get(m, ""), d_w=d_w,
                           liens=liens, tete=tete, prec=prec))
    if avec_dico:
        print(f"définition trouvée dans le Wiktionnaire pour {sum(bool(e['d_w']) for e in essais)}/{len(essais)} mots,"
              f" hyperonymes ou synonymes pour {sum(bool(e['liens']) for e in essais)}", flush=True)

    configs = [
        ("A. définition LLM, candidats spaCy", dict(src="llm", liens=False, briq=False)),
        ("B. A + briques fréquentes", dict(src="llm", liens=False, briq=True)),
    ]
    if avec_dico:
        configs += [
            ("C. définition Wiktionnaire + briques", dict(src="w", liens=False, briq=True)),
            ("D. C + hyperonymes et synonymes", dict(src="w", liens=True, briq=True)),
        ]
    cache_lect = CACHE_LECT.replace(".json", "_" + a.modele_lect.replace(":", "_") + ".json")
    lect_cache = charger(cache_lect, {})
    print("\nconfiguration                               rappel   top1   top3  top10", flush=True)
    resultats = {}
    for nom, cf in configs:
        rangs, rappel, details = [], 0, []
        for e in essais:
            definition = (e["d_w"] or e["d_llm"]) if cf["src"] == "w" else e["d_llm"]
            liens = e["liens"] if cf["liens"] else []
            cands = C.candidats(e["m"], e["cl"], definition, vec, liens, e["tete"], e["prec"], avec_briques=cf["briq"])
            rappel += all(r in cands for r in e["fr"])
            opts = C.options_paires(cands, e["cl"])
            notes = C.noter(definition, opts, liens=liens)
            ordre = [o for _, o in notes]
            rangs.append(ordre.index(e["gold"]) + 1 if e["gold"] in ordre else None)
            details.append((e, definition, ordre[:a.top_lect]))
        sc = mesurer(essais, rangs)
        resultats[nom] = (rangs, details)
        print(f"  {nom:42} {rappel / len(essais) * 100:5.0f} % {sc[1] * 100:5.0f} % {sc[3] * 100:5.0f} % "
              f"{sc[10] * 100:5.0f} %", flush=True)

    if a.lectures:
        nom = "B. A + briques fréquentes"                   # la meilleure base mesurée
        _, details = resultats[nom]
        a_lire = sorted({o for _, _, top in details for o in top if o not in lect_cache})
        print(f"\nétape 4 : {len(a_lire)} options à dire en phrases par {a.modele_lect} …", flush=True)
        C.decharger(C.MODELE_EMBED, embed=True)
        t = time.time()
        for i in range(0, len(a_lire), 48):
            lect_cache.update(C.lectures(a_lire[i:i + 48], a.modele_lect))
            json.dump(lect_cache, open(cache_lect, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
            print(f"  {min(i + 48, len(a_lire))}/{len(a_lire)} ({time.time() - t:.0f} s)", flush=True)
        C.decharger(a.modele_lect)
        rangs = []
        for e, definition, top in details:
            notes = C.noter(definition, top, textes=lect_cache, liens=e["liens"])
            ordre = [o for _, o in notes]
            rangs.append(ordre.index(e["gold"]) + 1 if e["gold"] in ordre else None)
        sc = mesurer(essais, rangs)
        print(f"  {'E. B + lectures (' + a.modele_lect + ')':42} {'':7} {sc[1] * 100:5.0f} % {sc[3] * 100:5.0f} % "
              f"{sc[10] * 100:5.0f} %", flush=True)
        resultats["E"] = (rangs, [(e, d, [o for _, o in C.noter(d, top, textes=lect_cache, liens=e["liens"])])
                                  for e, d, top in details])

    if a.detail:
        cle = "E" if "E" in resultats else configs[-1][0]
        rangs, details = resultats[cle]
        print(f"\ndétail ({cle}) :")
        for (e, definition, ordre), r in zip(details, rangs):
            print(f"  {e['m']:14} attendu {e['gold']:20} rang {str(r or '—'):>3}  top3 : {', '.join(ordre[:3])}")
            print(f"  {'':14} définition : {definition[:110]}")


if __name__ == "__main__":
    main()
