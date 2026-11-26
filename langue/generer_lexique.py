"""Génère le lexique de la langue construite (v0.1).

Usage : python -m langue.generer_lexique [concepts.csv] [sortie.csv] [--tout]
(par défaut : langue/data/concepts.csv -> langue/data/lexique.csv)

Par défaut, le générateur est incrémental : les racines déjà présentes dans le lexique
sont conservées et seuls les nouveaux concepts reçoivent une racine. --tout repart de zéro
(toutes les racines changent : à éviter une fois la langue en usage).

Tout ce qui est réglable est dans la section PARAMÈTRES ci-dessous.
Pour changer la source des concepts, il suffit de fournir un autre CSV
avec les colonnes : rang, concept, classe, genre (rang 1 = le plus fréquent ;
genre m/f pour les noms, utilisé par le traducteur inverse).

Les racines de 2 syllabes à distance ≥ 2 sont limitées (~540). Les mots plus rares
se forment par composition : voir langue/data/composes.csv.
"""
import csv
import itertools
import random
import sys

# ============================ PARAMÈTRES ============================

GRAINE = 42            # même graine = même lexique ; changer pour un autre tirage
DISTANCE_MIN = 2       # nb minimal de traits différents entre deux racines
TOLERANCE_COUT = 0.3   # marge au-dessus du coût minimal parmi laquelle on tire au hasard

# Grille de base : consonne -> (lieu, mode). Seules ces consonnes forment des racines.
# (voisées = nombres, h = particules de phrase, r = pronoms, tʃ = phase, ʔ = négation)
CONSONNES = {
    "p": ("lèvres", "occlusive"), "t": ("avant", "occlusive"), "k": ("arrière", "occlusive"),
    "f": ("lèvres", "fricative"), "s": ("avant", "fricative"), "x": ("arrière", "fricative"),
    "m": ("lèvres", "nasale"),    "n": ("avant", "nasale"),    "ŋ": ("arrière", "nasale"),
    "w": ("lèvres", "spirante"),  "l": ("avant", "spirante"),  "j": ("arrière", "spirante"),
}
VOYELLES = ["a", "e", "i", "o", "u"]

# Coût de « facilité » (Huffman : les concepts fréquents reçoivent les sons les plus simples).
# 0 = son très répandu et robuste ; plus c'est haut, plus il est rare ou fragile.
COUT_CONSONNE = {"p": 0, "t": 0, "k": 0, "m": 0, "n": 0, "l": 0.3, "w": 0.5, "j": 0.5,
                 "s": 0.5, "f": 1.0, "x": 1.5, "ŋ": 2.0}
COUT_VOYELLE = {"a": 0, "i": 0, "u": 0, "e": 0.4, "o": 0.4}
PENALITE_SYLLABE_REPETEE = 0.5

# Consonnes interdites en début de racine (x se confond avec h, qui ouvre les particules de phrase)
INITIALES_INTERDITES = {"x"}  # « papa », « titi » : évités sauf si rien de mieux

# Tableau croisé (démonstratifs / interrogatifs) : syllabe de type + syllabe de catégorie.
TYPES = ["question", "proche", "lointain", "quelque", "tout", "aucun"]
CATEGORIES = ["personne", "chose", "lieu", "temps", "manière", "quantité", "raison"]
SENS_CORRELATIFS = {
    ("question", "personne"): "qui", ("question", "chose"): "quoi", ("question", "lieu"): "où",
    ("question", "temps"): "quand", ("question", "manière"): "comment",
    ("question", "quantité"): "combien", ("question", "raison"): "pourquoi",
    ("proche", "personne"): "celui-ci", ("proche", "chose"): "ceci", ("proche", "lieu"): "ici",
    ("proche", "temps"): "maintenant", ("proche", "manière"): "ainsi",
    ("proche", "quantité"): "autant", ("proche", "raison"): "pour ça",
    ("lointain", "personne"): "celui-là", ("lointain", "chose"): "cela",
    ("lointain", "lieu"): "là-bas", ("lointain", "temps"): "alors",
    ("quelque", "personne"): "quelqu'un", ("quelque", "chose"): "quelque chose",
    ("quelque", "lieu"): "quelque part", ("quelque", "temps"): "un jour",
    ("tout", "personne"): "tout le monde", ("tout", "chose"): "tout",
    ("tout", "lieu"): "partout", ("tout", "temps"): "toujours",
    ("aucun", "personne"): "personne", ("aucun", "chose"): "rien",
    ("aucun", "lieu"): "nulle part", ("aucun", "temps"): "jamais",
    ("lointain", "manière"): "de cette façon-là", ("lointain", "quantité"): "tant que ça",
    ("lointain", "raison"): "pour cette raison-là",
    ("quelque", "manière"): "d'une façon ou d'une autre", ("quelque", "quantité"): "un peu",
    ("quelque", "raison"): "pour une raison quelconque",
    ("tout", "manière"): "de toutes les façons", ("tout", "quantité"): "en entier",
    ("tout", "raison"): "pour toutes les raisons",
    ("aucun", "manière"): "en aucune façon", ("aucun", "quantité"): "pas une miette",
    ("aucun", "raison"): "sans raison",
}

# ====================================================================

SYLLABES = [c + v for c in CONSONNES for v in VOYELLES]


from functools import lru_cache


@lru_cache(maxsize=None)
def traits(racine):
    """Une racine (2 syllabes) -> 6 traits : lieu, mode, voyelle, deux fois."""
    out = []
    for syl in racine:
        c, v = syl[:-1], syl[-1]
        out += [*CONSONNES[c], v]
    return tuple(out)


def distance(a, b):
    return sum(x != y for x, y in zip(traits(a), traits(b)))


def cout(racine):
    total = 0.0
    for syl in racine:
        total += COUT_CONSONNE[syl[:-1]] + COUT_VOYELLE[syl[-1]]
    if racine[0] == racine[1]:
        total += PENALITE_SYLLABE_REPETEE
    return total


def ecrire(racine):
    return "".join(racine)


def choisir(candidats, rng):
    """Tire au hasard parmi les candidats proches du coût minimal."""
    meilleur = min(cout(r) for r in candidats)
    proches = [r for r in candidats if cout(r) <= meilleur + TOLERANCE_COUT]
    return rng.choice(proches)


def decouper(racine):
    """'kaki' -> ('ka', 'ki') : toutes les consonnes de la grille tiennent en un caractère."""
    return (racine[:2], racine[2:])


def generer(concepts, existant=None):
    """Attribue une racine à chaque concept.

    existant : lignes d'un lexique déjà publié. Leurs racines sont gardées telles quelles
    (on ne renomme jamais un mot déjà en usage) et seuls les nouveaux concepts sont tirés.
    """
    rng = random.Random(GRAINE)
    toutes = [r for r in itertools.product(SYLLABES, repeat=2) if r[0][:-1] not in INITIALES_INTERDITES]
    prises = []      # racines déjà attribuées (contrainte de distance)
    resultat = []

    if existant:
        connus = {l["concept"] for l in existant}
        infos = {l["concept"]: l for l in concepts}
        for l in existant:
            prises.append(decouper(l["racine"]))
            resultat.append({**l, **{k: v for k, v in infos.get(l["concept"], {}).items() if k != "rang"},
                             "rang": l["rang"]})
        syl_type = syl_cat = None   # tableau croisé déjà dans le lexique existant
        nouveaux = [l for l in concepts if l["concept"] not in connus]
    else:
        # 1. Tableau croisé : 6 + 7 syllabes distinctes, tirées parmi les plus faciles.
        faciles = sorted(SYLLABES, key=lambda s: COUT_CONSONNE[s[:-1]] + COUT_VOYELLE[s[-1]])
        pool = faciles[:30]
        rng.shuffle(pool)
        syl_type = dict(zip(TYPES, pool[:6]))
        syl_cat = dict(zip(CATEGORIES, pool[6:13]))
        for t in TYPES:
            for c in CATEGORIES:
                r = (syl_type[t], syl_cat[c])
                prises.append(r)
                sens = SENS_CORRELATIFS.get((t, c), f"({t} × {c})")
                resultat.append({"rang": "", "concept": sens, "classe": "corrélatif",
                                 "racine": ecrire(r), "cout": cout(r)})
        nouveaux = concepts

    # 2. Concepts, du plus fréquent au moins fréquent.
    valides = [r for r in toutes
               if r not in prises and all(distance(r, p) >= DISTANCE_MIN for p in prises)]
    for ligne in sorted(nouveaux, key=lambda l: int(l["rang"])):
        if not valides:
            raise SystemExit(f"Plus de racine disponible pour « {ligne['concept']} » : "
                             "ajoute-le plutôt comme composé dans langue/data/composes.csv")
        r = choisir(valides, rng)
        prises.append(r)
        valides = [v for v in valides if v != r and distance(v, r) >= DISTANCE_MIN]
        resultat.append({**ligne, "racine": ecrire(r), "cout": cout(r)})

    return resultat, syl_type, syl_cat, len(valides)


def main():
    import os
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    tout = "--tout" in sys.argv
    data = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
    src = args[0] if len(args) > 0 else os.path.join(data, "concepts.csv")
    dst = args[1] if len(args) > 1 else os.path.join(data, "lexique.csv")
    with open(src, encoding="utf-8") as f:
        concepts = list(csv.DictReader(f))
    existant = None
    if not tout and os.path.exists(dst):
        with open(dst, encoding="utf-8") as f:
            existant = list(csv.DictReader(f))
    lexique, syl_type, syl_cat, libres = generer(concepts, existant)
    with open(dst, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["rang", "concept", "classe", "genre", "racine", "cout"])
        w.writeheader()
        w.writerows({k: l.get(k, "") for k in w.fieldnames} for l in lexique)
    ajout = len(lexique) - len(existant) if existant else len(lexique)
    print(f"{len(lexique)} racines dans {dst} ({ajout} nouvelles"
          f"{', les anciennes sont inchangées' if existant else ''})")
    print(f"Racines encore libres (distance ≥ {DISTANCE_MIN}) : {libres}")
    if syl_type:
        print("Syllabes de type :", syl_type)
        print("Syllabes de catégorie :", syl_cat)


if __name__ == "__main__":
    main()
