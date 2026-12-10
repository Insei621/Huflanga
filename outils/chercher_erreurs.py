"""Cherche les erreurs de traduction en masse, par aller-retour, hors ligne.

    python outils/chercher_erreurs.py                 les textes de textes/ et de livres/
    python outils/chercher_erreurs.py --limite 200    200 phrases par fichier (essai rapide)

Chaque phrase est traduite en huflanga, retraduite en français, puis comparée au départ.
Dans resultats/ :
  erreurs.md    les suspects regroupés, les plus fréquents d'abord, avec des exemples
  erreurs.csv   la même liste : écris « normal » dans « jugement » pour ne plus voir un groupe
Ce sont des suspects : la retraduction fait aussi des fautes. Rien n'est modifié.
"""
import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from itertools import islice
from pathlib import Path

RACINE_PROJET = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE_PROJET))
sys.path.insert(0, str(RACINE_PROJET / "outils"))

from analyser_textes import lire, lire_csv  # noqa: E402
from audit_traduction import phrases, racines_de  # noqa: E402
from langue import inverse  # noqa: E402
from langue.lexique import PARTICULES, chercher, norm  # noqa: E402
from langue.traducteur import CORREL_NEGATIFS, Traducteur  # noqa: E402

# verbes que la grammaire rend sans mot propre : leur disparition est normale
GRAMMAIRE = {"être", "avoir", "faire", "pouvoir", "devoir", "falloir", "aller", "venir"}
NEGATION = re.compile(r"\b(?:ne|n['’])\b.*?\b(?:pas|jamais|rien|personne|point|plus|aucune?)\b", re.I)
# tout ce qui justifie une négation en huflanga (« il n'osait » est négatif sans « pas »)
SIGNE_NEGATIF = re.compile(r"\b(?:ne|non|ni|sans|aucune?|nulle?|pas|jamais|encore|plus)\b|\bn['’]", re.I)
# du plus probablement fautif au moins probable
TYPES = {"plantage": "Le programme plante",
         "vide": "Phrase qui ne donne aucune traduction",
         "perdu": "Mot connu du dictionnaire mais absent du huflanga",
         "négation": "Négation perdue ou ajoutée",
         "ignoré": "Élément que le traducteur dit avoir ignoré",
         "retour": "Présent en huflanga mais perdu à la retraduction (souvent le retour)"}
COLONNES = ["type", "detail", "nombre", "jugement", "exemple", "huflanga", "retour"]


def sens(mot):
    """Les racines d'un mot français (sans particules), pour que les synonymes comptent comme égaux."""
    parties = chercher(mot)
    return frozenset(p for p in parties if p not in PARTICULES) if parties else None


def suspects(original, traduction, notes, retour, doc, doc_retour):
    """Ce qui paraît s'être perdu : liste de (type, détail)."""
    trouves = []
    mots_retour = {norm(x) for t in doc_retour for x in (t.lemma_, t.text)}
    sens_retour = {sens(m) for m in mots_retour} - {None}
    racines = racines_de(traduction)
    signales = " ".join(notes).casefold()
    for t in doc:
        mot = norm(t.lemma_)
        if t.pos_ not in ("NOUN", "VERB", "ADJ") or mot in GRAMMAIRE or len(mot) < 2 \
                or not mot.replace("-", "").isalpha() or f"« {mot} »" in signales:
            continue
        voulu = sens(mot) or sens(t.text)
        if voulu is None or mot in mots_retour or norm(t.text) in mots_retour or voulu in sens_retour:
            continue                                      # mot inconnu (vocabulaire) ou bien revenu
        trouves.append(("retour" if voulu <= racines else "perdu", mot))
    mots = {m.casefold() for m in traduction.split()}
    nie = bool(NEGATION.search(original))
    marque = any(m.startswith("ʔ") for m in mots) or any(m.split("-")[0] in CORREL_NEGATIFS | {"loke"} for m in mots)
    if nie and not marque:
        trouves.append(("négation", "perdue"))
    elif not nie and any(m.startswith("ʔ") for m in mots) and not SIGNE_NEGATIF.search(original):
        trouves.append(("négation", "ajoutée"))
    for note in notes:
        if note.startswith("élément ignoré"):
            trouves.append(("ignoré", note.rsplit("(", 1)[-1].rstrip(")")))
        elif note.startswith("pronom non traduit"):
            trouves.append(("ignoré", note.casefold()))
    return list(dict.fromkeys(trouves))


def examiner(originales, traducteur):
    """[français] -> {(type, détail): [(français, huflanga, retour)]}."""
    traduites = []
    groupes = defaultdict(list)
    for i, original in enumerate(originales, 1):
        try:
            traduction, notes = traducteur.traduire(original)
        except Exception as erreur:                       # sur un livre, une phrase ne doit pas tout arrêter
            groupes["plantage", f"à l'aller, {type(erreur).__name__}: {erreur}"[:100]].append((original, "", ""))
        else:
            if not traduction.strip():
                groupes["vide", "aucune traduction"].append((original, "", ""))
            else:
                try:
                    traduites.append((original, traduction, notes, inverse.traduire(traduction)[0]))
                except Exception as erreur:
                    cle = ("plantage", f"au retour, {type(erreur).__name__}: {erreur}"[:100])
                    groupes[cle].append((original, traduction, ""))
        if i % 200 == 0:
            print(f"  {i}/{len(originales)} phrases", flush=True)
    docs = traducteur.nlp.pipe(x[0] for x in traduites)
    docs_retour = traducteur.nlp.pipe(x[3] for x in traduites)
    for (original, traduction, notes, retour), doc, doc_retour in zip(traduites, docs, docs_retour):
        for cle in suspects(original, traduction, notes, retour, doc, doc_retour):
            groupes[cle].append((original, traduction, retour))
    return groupes


def ecrire(sortie, groupes, total):
    sortie.mkdir(parents=True, exist_ok=True)
    chemin = sortie / "erreurs.csv"
    juges = {(l["type"], l["detail"]): l for l in lire_csv(chemin) if (l.get("jugement") or "").strip()}
    ordre = sorted(groupes, key=lambda c: (list(TYPES).index(c[0]), -len(groupes[c]), c[1]))
    lignes = []
    for cle in ordre:
        original, traduction, retour = groupes[cle][0]
        lignes.append({"type": cle[0], "detail": cle[1], "nombre": len(groupes[cle]),
                       "jugement": juges.get(cle, {}).get("jugement", ""),
                       "exemple": original, "huflanga": traduction, "retour": retour})
    lignes += [l for cle, l in juges.items() if cle not in groupes]     # les jugements ne se perdent pas
    with open(chemin, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLONNES, delimiter=";", extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(lignes)

    visibles = [c for c in ordre if juges.get(c, {}).get("jugement", "").strip().lower() != "normal"]
    texte = ["# Suspects à examiner", "",
             f"{total} phrases lues. Les groupes jugés « normal » sont masqués. La retraduction fait aussi "
             "des fautes : lis l'exemple avant de conclure.", ""]
    for type_, titre in TYPES.items():
        cles = sorted((c for c in visibles if c[0] == type_), key=lambda c: (-len(groupes[c]), c[1]))
        if not cles:
            continue
        texte.extend([f"## {titre} ({len(cles)} groupes)", ""])
        for cle in cles[:25]:
            texte.extend([f"### {cle[1]} · {len(groupes[cle])} fois", ""])
            for original, traduction, retour in sorted(groupes[cle], key=lambda x: len(x[0]))[:3]:
                texte.extend([f"- {original}", f"  - huflanga : {traduction}", f"  - retour : {retour}"])
            texte.append("")
    (sortie / "erreurs.md").write_text("\n".join(texte) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--textes", type=Path, nargs="+",
                        default=[RACINE_PROJET / "textes", RACINE_PROJET / "livres"], help="dossiers à lire")
    parser.add_argument("--resultats", type=Path, default=RACINE_PROJET / "resultats")
    parser.add_argument("--limite", type=int, help="nombre maximal de phrases par fichier")
    args = parser.parse_args()
    fichiers = sorted(f for d in args.textes for f in d.rglob("*") if f.is_file() and f.suffix.lower() in (".txt", ".md"))
    if not fichiers:
        parser.exit(1, f"Aucun fichier .txt ou .md dans textes/ ni livres/\n")
    originales = [p for f in fichiers for p in islice(phrases(lire(f)), args.limite)]
    print(f"{len(originales)} phrases à examiner…", flush=True)
    groupes = examiner(originales, Traducteur())
    try:
        ecrire(args.resultats, groupes, len(originales))
    except PermissionError as erreur:
        parser.exit(1, f"Fichier verrouillé (ferme-le dans Excel puis recommence) : {erreur.filename}\n")
    print(f"Terminé : ouvre {args.resultats / 'erreurs.md'}")


if __name__ == "__main__":
    main()
