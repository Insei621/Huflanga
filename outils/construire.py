"""Reconstruit les fichiers dérivés du lexique.

  web/atelier.html   l'atelier (construire et décoder des phrases), lexique intégré
  wiki/Lexique.md    le lexique en tableau lisible (page du wiki)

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

# --- wiki/Lexique.md
TYPES = [("question", "po"), ("proche", "nu"), ("lointain", "mi"), ("quelque", "ne"), ("tout", "ke"), ("aucun", "ka")]
CATS = [("personne", "tu"), ("chose", "na"), ("lieu", "mu"), ("temps", "la"), ("manière", "ma"),
        ("quantité", "mo"), ("raison", "si")]
cor = {l["racine"]: l["concept"] for l in lignes if l["classe"] == "corrélatif"}
concepts = [l for l in lignes if l["classe"] != "corrélatif"]
MENU = '[Accueil](Accueil.md) · [Prononciation](Prononciation.md) · [Phonologie](Phonologie.md) · [Le verbe](Le-verbe.md) · [Le nom](Le-nom.md) · [La phrase](La-phrase.md) · [Nombres](Nombres.md) · [Lexique](Lexique.md) · [Exemples](Exemples.md) · [Avantages](Avantages.md) · [Couverture](Couverture.md) · [Décisions](Decisions.md) · [Outils](Outils.md)'
COMPOSITION = '''## Comment se forment les mots

Les racines de 2 syllabes ne suffisent pas pour tout dire : avec la distance minimale de 2 traits, la grille n'en offre qu'environ 540, et le lexique en utilise 500. Les racines sont donc réservées aux concepts fréquents, et les autres mots se **composent** avec la grammaire déjà en place, sans règle nouvelle.

- **Nom composé** : les premières racines se placent devant la tête comme des épithètes, et la tête porte la trame et l'accent. kosa PIti-ta = à l'aube (commencer + jour) ; tifi LAma-wa = le professeur (école + personne).
- **Verbe composé** : la précision se place devant le verbe comme un adverbe, et le verbe prend l'accent. lepe PEsun = il blanchit (blanc + devenir).
- **Avec une particule** : la valence ou la phase après le verbe. jaji-pa ǁa = j'enseigne (faire apprendre) ; chaud + ǁa = chauffer ; mawa-pa ǀo = je me réveille (arrêter de dormir).
- **Synonyme** : un mot français rendu par une racine existante (regarder = maka, voir).
- **Nom ou verbe** : comme toute racine, un composé peut servir de nom ou de verbe (calcul / calculer = nombre + penser).

La liste vit dans `langue/data/composes.csv`. Une suite de racines peut toujours se lire littéralement : kosa PIti, c'est aussi « le début du jour ». Comme en chinois ou en toki pona, c'est le contexte qui tranche.
'''
md = [MENU, "", "# Lexique", "", COMPOSITION, "## Les racines", "",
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
open(os.path.join(RACINE, "wiki", "Lexique.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
print(f"ok : web/atelier.html et wiki/Lexique.md ({len(lignes)} racines)")
