"""Reconstruit les fichiers dérivés du lexique.

  web/atelier.html   l'atelier (construire et décoder des phrases), lexique intégré
  docs/lexique.md    le lexique en tableau lisible

Usage (depuis la racine du dépôt) : python outils/construire.py
À relancer après chaque modification de langue/data/lexique.csv.
"""
import csv
import json
import os

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEXIQUE = os.path.join(RACINE, "langue", "data", "lexique.csv")

with open(LEXIQUE, encoding="utf-8") as f:
    lignes = list(csv.DictReader(f))

# --- atelier
lex = [{"r": l["racine"], "c": l["concept"], "k": l["classe"]} for l in lignes]
modele = open(os.path.join(RACINE, "web", "src", "atelier_modele.html"), encoding="utf-8").read()
page = modele.replace("/*LEX*/", json.dumps(lex, ensure_ascii=False, separators=(",", ":")))
open(os.path.join(RACINE, "web", "atelier.html"), "w", encoding="utf-8").write(page)

# --- docs/lexique.md
TYPES = [("question", "po"), ("proche", "nu"), ("lointain", "mi"), ("quelque", "ne"), ("tout", "ke"), ("aucun", "ka")]
CATS = [("personne", "tu"), ("chose", "na"), ("lieu", "mu"), ("temps", "la"), ("manière", "ma"),
        ("quantité", "mo"), ("raison", "si")]
cor = {l["racine"]: l["concept"] for l in lignes if l["classe"] == "corrélatif"}
concepts = [l for l in lignes if l["classe"] != "corrélatif"]
md = ["# Lexique v0.1", "",
      f"{len(lignes)} racines générées par `langue/generer_lexique.py` à partir de `langue/data/concepts.csv`. "
      "Racines de 2 syllabes prises dans la grille de base, au moins 2 traits de différence entre deux racines, "
      "sons les plus simples pour les concepts les plus fréquents, aucune racine commençant par x. "
      "Fichier généré par `outils/construire.py` : ne pas modifier à la main.", "",
      "## Tableau croisé (démonstratifs et interrogatifs)", "",
      "| | " + " | ".join(f"{c} (-{s})" for c, s in CATS) + " |",
      "| --- " * (len(CATS) + 1) + "|"]
for t, ts in TYPES:
    md.append(f"| {t} ({ts}-) | " + " | ".join(f"{ts}{cs} : {cor.get(ts + cs, '')}" for _, cs in CATS) + " |")
md += ["", "## Concepts", "", "| Rang | Concept | Classe | Racine |", "| --- | --- | --- | --- |"]
md += [f"| {l['rang']} | {l['concept']} | {l['classe']} | {l['racine']} |" for l in concepts]

# --- composés et synonymes (langue/data/composes.csv)
racine_de = {}
for l in lignes:
    for part in l["concept"].split(" (")[0].split(" / "):
        racine_de.setdefault(part.strip().lower(), l["racine"])
with open(os.path.join(RACINE, "langue", "data", "composes.csv"), encoding="utf-8") as f:
    composes = list(csv.DictReader(f))


def forme(c):
    parts = [p.strip() for p in c["composition"].split("+")]
    mots = [p if p[0] in "ǁǀ" else racine_de.get(p.lower(), f"?{p}") for p in parts]
    racines = [m for m in mots if m[0] not in "ǁǀ"]
    if len(racines) > 1:   # la tête porte l'accent
        i = mots.index(racines[-1])
        mots[i] = mots[i][:2].upper() + mots[i][2:]
    return " ".join(mots)


vrais = [c for c in composes if "+" in c["composition"]]
syn = [c for c in composes if "+" not in c["composition"]]
md += ["", "## Composés", "",
       f"{len(vrais)} mots formés de plusieurs racines, d'après `langue/data/composes.csv`. Les premières racines "
       "sont des épithètes (ou des adverbes devant un verbe), la dernière porte la trame et l'accent ; "
       "ǁa (causatif) et ǀ… (phase) se placent après le verbe.", "",
       "| Mot | Composition | Forme | Classe |", "| --- | --- | --- | --- |"]
md += [f"| {c['mot']} | {c['composition'].replace('+', ' + ')} | {forme(c)} | {c['classe']} |"
       for c in sorted(vrais, key=lambda c: c["mot"])]
md += ["", "## Synonymes", "", f"{len(syn)} mots français rendus par une racine existante.", "",
       "| Mot | Rendu par | Racine |", "| --- | --- | --- |"]
md += [f"| {c['mot']} | {c['composition']} | {forme(c)} |" for c in sorted(syn, key=lambda c: c["mot"])]
open(os.path.join(RACINE, "docs", "lexique.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
print(f"ok : web/atelier.html et docs/lexique.md ({len(lignes)} racines)")
