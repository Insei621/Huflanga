"""Diagnostic de couverture du lexique et choix des racines libres (codage parcimonieux par paires).

  py -3.13 outils/couverture.py

1. Diagnostic : pour chaque mot fréquent absent (langue/data/propositions.csv), on mesure à quel point son
   sens est approché par une racine seule ou par une paire de racines (vecteurs spaCy, somme normalisée,
   comme une composition précision + tête). Les mots mal couverts sont regroupés en zones de sens,
   pondérées par la fréquence : ce sont les trous du lexique.
2. Racines libres : on simule le générateur pour savoir combien de racines peuvent encore être créées
   (distance ≥ 2), puis on les choisit une à une, gloutonnement : à chaque tour, le mot qui, devenu racine,
   améliore le plus la couverture pondérée de tous les autres (seul, ou en paire avec une racine existante).
   C'est du codage parcimonieux à 2 atomes par mot, la règle de composition de Huflanga.

Écrit wiki/Couverture.md (le rapport) et langue/data/racines_proposees.csv (à relire ; rien n'est ajouté
au lexique). Pour en adopter une : l'ajouter à langue/data/concepts.csv, puis python -m langue.generer_lexique.
"""
import csv
import os
import sys

import numpy as np
import spacy

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from langue.lexique import RACINES, norm  # noqa: E402
from langue import generer_lexique as gen  # noqa: E402

PROPOSITIONS = os.path.join(RACINE, "langue", "data", "propositions.csv")
SORTIE_CSV = os.path.join(RACINE, "langue", "data", "racines_proposees.csv")
SORTIE_MD = os.path.join(RACINE, "wiki", "Couverture.md")
TOP = 30            # paires cherchées parmi les 30 racines les plus proches de chaque mot
SEUIL_BIEN = 0.60   # au-dessus : mot bien couvert
FAUX_AMIS = {"sein"}
MENU = ("[Accueil](Accueil.md) · [Prononciation](Prononciation.md) · [Phonologie](Phonologie.md) · "
        "[Le verbe](Le-verbe.md) · [Le nom](Le-nom.md) · [La phrase](La-phrase.md) · [Nombres](Nombres.md) · "
        "[Lexique](Lexique.md) · [Exemples](Exemples.md) · [Avantages](Avantages.md) · [Décisions](Decisions.md) · "
        "[Outils](Outils.md)")


def places_libres():
    """Combien de nouvelles racines le générateur peut encore créer (simulation, sans rien écrire)."""
    with open(os.path.join(RACINE, "langue", "data", "lexique.csv"), encoding="utf-8") as f:
        existant = list(csv.DictReader(f))
    with open(os.path.join(RACINE, "langue", "data", "concepts.csv"), encoding="utf-8") as f:
        concepts = list(csv.DictReader(f))
    n, dernier = 0, max(int(c["rang"]) for c in concepts if c.get("rang"))
    essai = list(concepts)
    while True:
        essai.append({"rang": str(dernier + n + 1), "concept": f"__essai{n}", "classe": "nom", "genre": "m"})
        try:
            gen.generer(essai, existant)
        except SystemExit:
            return n
        n += 1
        if n > 300:
            return n


def unit(m):
    return m / (np.linalg.norm(m, axis=-1, keepdims=True) + 1e-9)


def main():
    nlp = spacy.load("fr_core_news_lg")
    # atomes : les racines du lexique (nom, verbe, qualité, outil) qui ont un vecteur
    atomes = [i["fr"] for i in RACINES.values() if i["classe"] in ("nom", "verbe", "qualité", "outil")
              and " " not in i["fr"] and i["fr"] not in FAUX_AMIS and nlp.vocab[i["fr"]].has_vector]
    A = unit(np.array([nlp.vocab[a].vector for a in atomes], dtype="float32"))
    # mots manquants, avec leur poids de fréquence (loi de Zipf : poids ~ 1 / rang)
    with open(PROPOSITIONS, encoding="utf-8-sig") as f:
        lignes = [l for l in csv.DictReader(f) if nlp.vocab[l["mot"]].has_vector]
    mots = [l["mot"] for l in lignes]
    poids = np.array([1.0 / float(l["rang"]) ** 0.8 for l in lignes], dtype="float32")
    poids /= poids.sum()
    Wv = unit(np.array([nlp.vocab[m].vector for m in mots], dtype="float32"))

    # ---- couverture actuelle : meilleure racine seule ou meilleure paire (parmi les TOP plus proches)
    S = Wv @ A.T                                         # mots × atomes
    top = np.argsort(-S, axis=1)[:, :TOP]
    seul = S.max(axis=1)
    AA = A @ A.T
    paire = np.zeros(len(mots), dtype="float32")
    meilleure = [""] * len(mots)
    for i in range(len(mots)):
        t = top[i]
        s = S[i, t]
        num = s[:, None] + s[None, :]
        den = np.sqrt(2 + 2 * AA[np.ix_(t, t)])
        sc = num / den
        np.fill_diagonal(sc, -1)
        k = np.unravel_index(np.argmax(sc), sc.shape)
        paire[i] = sc[k]
        meilleure[i] = f"{atomes[t[k[0]]]} + {atomes[t[k[1]]]}"
    couverture = np.maximum(seul, paire)
    avant = float((poids * couverture).sum())

    # ---- 1. diagnostic : zones de sens mal couvertes (k-moyennes sur les mots mal couverts)
    mal = np.where(couverture < SEUIL_BIEN)[0]
    k = min(20, max(2, len(mal) // 25))
    X, pw = Wv[mal], poids[mal]
    rng = np.random.default_rng(0)
    C = X[rng.choice(len(X), k, replace=False)]
    for _ in range(30):
        lab = np.argmax(X @ C.T, axis=1)
        for j in range(k):
            if (lab == j).any():
                C[j] = unit((X[lab == j] * pw[lab == j, None]).sum(axis=0))
    zones = []
    for j in range(k):
        idx = mal[lab == j]
        if not len(idx):
            continue
        idx = idx[np.argsort(-poids[idx])]
        zones.append((float(poids[idx].sum()), [mots[i] for i in idx[:8]], len(idx)))
    zones.sort(reverse=True)

    # ---- 2. choix glouton des racines libres
    libres = places_libres()
    print(f"places libres pour de nouvelles racines : {libres}")
    # candidats : des mots simples, pas déjà traduisibles (dérivés), pas réglés par la grammaire
    jours = {"lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"}
    cand = [i for i, l in enumerate(lignes) if l["classe"] in ("nom", "verbe", "qualité")
            and not l["source"].startswith("dérivé") and "-" not in l["mot"] and l["mot"] not in jours
            and not (l["classe"] == "verbe" and not l["mot"].endswith(("er", "ir", "re", "oir")))
            and not l["mot"].endswith("ment")]
    Cv = Wv[cand]
    WC = Wv @ Cv.T                                       # mots × candidats
    CA = Cv @ A.T                                        # candidats × atomes
    best = couverture.copy()
    choisis, pris = [], set()
    for tour in range(libres):
        gains = np.zeros(len(cand), dtype="float32")
        nouveaux = []
        for j in range(len(cand)):
            # couverture si le candidat j devient racine : seul, ou en paire avec une racine proche du mot
            s_ca = CA[j][top]                            # mots × TOP
            sc = (WC[:, j:j + 1] + S[np.arange(len(mots))[:, None], top]) / np.sqrt(2 + 2 * s_ca)
            nv = np.maximum(WC[:, j], sc.max(axis=1))
            nouveaux.append(nv)
            amelioration = poids * np.maximum(0, nv - best)
            amelioration[cand[j]] = 0                    # une brique se juge à ce qu'elle aide à composer
            gains[j] = float(amelioration.sum())
        for c in pris:
            gains[c] = -1
        j = int(np.argmax(gains))
        aide = np.argsort(-(poids * np.maximum(0, nouveaux[j] - best)))[:6]
        best = np.maximum(best, nouveaux[j])
        pris.add(j)
        l = lignes[cand[j]]
        print(f"  {tour + 1:2}. {l['mot']:16} ({l['classe']}) gain {gains[j] * 100:.2f}")
        choisis.append((gains[j], j, [mots[a] for a in aide if a != cand[j]][:5]))
    apres = float((poids * best).sum())

    # ---- sorties
    with open(SORTIE_CSV, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ordre", "concept", "classe", "genre", "gain", "rend_composables", "decision"])
        for n, (g, j, aide) in enumerate(choisis, 1):
            l = lignes[cand[j]]
            w.writerow([n, l["mot"], l["classe"], l["genre"], f"{g * 100:.2f}", ", ".join(aide), ""])
    md = [MENU, "", "# Couverture du lexique", "",
          "Page générée par `outils/couverture.py`. Elle mesure, pour les mots français fréquents absents du "
          "lexique, si leur sens peut être approché par une racine ou une paire de racines (vecteurs de sens), "
          "et propose les racines libres qui combleraient le mieux les trous. C'est une aide à la décision : "
          "les vecteurs rapprochent les mots qui apparaissent ensemble, pas toujours ceux qui partagent un sens "
          "élémentaire.", "",
          "## En bref", "",
          f"- **{len(mots)} mots fréquents absents** analysés ; **{len(mal)}** sont mal couverts "
          f"(aucune racine ni paire au-dessus de {SEUIL_BIEN}).",
          f"- **Couverture pondérée par la fréquence : {avant * 100:.1f} / 100** aujourd'hui, "
          f"**{apres * 100:.1f} / 100** avec les {libres} racines proposées.",
          f"- **Places libres** pour de nouvelles racines (2 syllabes, distance ≥ 2) : **{libres}**.", "",
          "## Les zones de sens mal couvertes", "",
          "Les mots mal couverts, regroupés par sens ; le poids est la part de l'usage qu'ils représentent.", "",
          "| Poids | Mots | Exemples |", "| --- | --- | --- |"]
    md += [f"| {p * 100:.1f} % | {n} | {', '.join(ex)} |" for p, ex, n in zones]
    md += ["", "## Racines proposées pour les places libres", "",
           "> **À prendre avec prudence.** Les vecteurs spaCy rapprochent les mots par leur forme (tous les mots "
           "en *-tion* se ressemblent) et par le corpus web : la liste ci-dessous contient des artefacts "
           "(*organisation*, *blog*…). Le diagnostic des zones ci-dessus est fiable ; ce choix-ci est une première "
           "piste, à refaire à partir des définitions des mots (voir la feuille de route).", "",
           "Choisies une à une : à chaque tour, le mot qui, devenu racine, améliore le plus la couverture des "
           "AUTRES mots (pas la sienne : une racine doit être une brique), seul ou en paire avec une racine "
           "existante. Les mots déjà traduisibles par dérivation, les mots composés en français et les jours de "
           "la semaine sont exclus. Liste à relire dans "
           "`langue/data/racines_proposees.csv` ; rien n'est ajouté au lexique.", "",
           "| Ordre | Concept | Classe | Gain | Rend composables |", "| --- | --- | --- | --- | --- |"]
    md += [f"| {n} | **{lignes[cand[j]]['mot']}** | {lignes[cand[j]]['classe']} | {g * 100:.2f} | {', '.join(aide)} |"
           for n, (g, j, aide) in enumerate(choisis, 1)]
    md += ["", "## Adopter une racine", "",
           "1. Ajouter une ligne à la fin de `langue/data/concepts.csv` (rang, concept, classe, genre).",
           "2. `python -m langue.generer_lexique` (incrémental : les racines existantes ne bougent pas).",
           "3. `python outils/construire.py` puis relancer ce diagnostic.", ""]
    with open(SORTIE_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print(f"\ncouverture pondérée : {avant * 100:.1f} -> {apres * 100:.1f}")
    print("ok : wiki/Couverture.md et langue/data/racines_proposees.csv")


if __name__ == "__main__":
    main()
