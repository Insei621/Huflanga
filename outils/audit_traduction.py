"""Audite la traduction d'un texte français vers le huflanga.

    python outils/audit_traduction.py livre.txt -o audit.md
    python outils/audit_traduction.py chapitre.txt --limite 50
    python outils/audit_traduction.py -  # texte UTF-8 sur l'entrée standard
    python outils/audit_traduction.py livre.txt --sans-racine manger -o sans_manger.md

--sans-racine (racine ou concept français, répétable) retraduit sans cette racine les phrases qui
l'utilisent, et compare. Rien n'est écrit dans le dictionnaire.

Le rapport est écrit en Markdown sur la sortie standard si -o est omis.
"""
import argparse
import copy
import re
import sys
from collections import Counter, defaultdict
from contextlib import contextmanager
from itertools import islice
from pathlib import Path
from unittest.mock import patch

import spacy

RACINE_PROJET = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE_PROJET))

from langue import traducteur as T  # noqa: E402
from langue.inverse import CATS, analyser  # noqa: E402
from langue.lexique import LEX, RACINES, chercher, norm  # noqa: E402
from langue.traducteur import Traducteur  # noqa: E402


EXEMPLES = 3
APPROXIMATION = re.compile(r"^« (.+?) » absent du lexique : rendu par « (.+?) »")
ABSENCE = re.compile(r"^(?:mot|verbe) absent du lexique : (.+)")
TROU = re.compile(r"«\s*([^»]*?)\s*»")      # mot français laissé tel quel dans la traduction


def phrases(texte):
    segmentation = spacy.blank("fr")
    segmentation.add_pipe("sentencizer")
    for paragraphe in re.split(r"\n\s*\n", texte):
        paragraphe = " ".join(paragraphe.split())
        # typographie des livres : tiret de dialogue, incise, guillemets (« » marque un mot non traduit)
        paragraphe = re.sub(r"^(?:--|—|–)\s*", "", paragraphe)
        paragraphe = re.sub(r"\s*(?:--|—|–)\s*", ", ", paragraphe)
        paragraphe = " ".join(re.sub(r"[«»“”_]", " ", paragraphe).split())
        paragraphe = re.sub(r"\b(Mr|Mrs|Dr)\.", r"\1", paragraphe)      # le point coupait la phrase
        if paragraphe:
            for phrase in segmentation(paragraphe).sents:
                if any(c.isalpha() for c in phrase.text):
                    yield phrase.text.strip()


def groupe_du_signal(note):
    if match := APPROXIMATION.match(note):
        return "Approximation", match[1].casefold()
    if match := ABSENCE.match(note):
        return "Absent", match[1].casefold()
    return "Autre difficulté", note


def racines_de(traduction):
    """Racines du lexique présentes dans une traduction ; les noms propres (en API) ne comptent pas."""
    trouvees, nom_propre = set(), False
    for mot in analyser(TROU.sub(" ", traduction)):
        if mot["type"] == "propre":                 # « ǃ matjø LAma-la » : rien avant la catégorie
            nom_propre = True
            continue
        racine = mot.get("racine")
        if nom_propre:
            if racine not in CATS:
                continue
            nom_propre = False
        if racine in RACINES:
            trouvees.add(racine)
    return trouvees


def trouver_racine(nom):
    """« kaki » ou « manger » -> « kaki »."""
    nom = norm(nom)
    if nom in RACINES:
        return nom
    if nom in LEX:
        return LEX[nom]
    composition = chercher(nom)
    detail = ""
    if composition:
        sorte = "un composé" if len(composition) > 1 else "un synonyme"
        detail = f" (« {nom} » est {sorte} : {' + '.join(composition)})"
    raise ValueError(f"racine inconnue : {nom}{detail}")


@contextmanager
def sans_racine(traducteur, exclue):
    """Retire une racine de tout ce que le traducteur peut écrire, le temps du bloc.

    L'analyse du français n'est pas touchée : les différences observées viennent de la seule
    exclusion. Les mots-outils écrits en dur dans le traducteur échappent à ce filtre ; le
    rapport les signale comme réapparitions.
    """
    def permis(mot):
        parties = chercher(mot)
        return None if parties and exclue in parties else parties

    voisins = copy.copy(traducteur.voisins)
    if voisins.ok:
        garde = [i for i, mot in enumerate(voisins.cles) if permis(mot)]
        voisins.cles = [voisins.cles[i] for i in garde]
        voisins.mat = voisins.mat[garde]

    parties_normales, lieu_normal, racine_normale = traducteur.parties, traducteur.mots_lieu, T.racine

    def parties(*args, **kwargs):
        with patch.object(T, "chercher", permis):   # seulement pendant la recherche d'un mot à écrire
            return parties_normales(*args, **kwargs)

    def mots_lieu(preposition, role):
        return lieu_normal(preposition, role) if permis(preposition) else [f"«{preposition}»"]

    def racine(mot):
        return f"«{mot}»" if racine_normale(mot) == exclue else racine_normale(mot)

    postpositions = {p: f"«{p}»" if r == exclue else r for p, r in T.POSTPOS.items()}
    with patch.object(traducteur, "voisins", voisins), patch.object(traducteur, "parties", parties), \
            patch.object(traducteur, "mots_lieu", mots_lieu), patch.object(T, "racine", racine), \
            patch.object(T, "POSTPOS", postpositions):
        yield


def longueur(traduction):
    return sum(any(c.isalnum() for c in mot) for mot in traduction.split())


def comparer(avant, notes_avant, apres, notes_apres, exclue):
    """Ce qui change quand on retire la racine : liste de (nature, détail)."""
    effets = []
    trous = Counter(TROU.findall(apres)) - Counter(TROU.findall(avant))
    for mot, nombre in trous.items():
        effets.append(("intraduisible", f"« {mot} » reste en français" + (f" ({nombre} fois)" if nombre > 1 else "")))
    for note in dict.fromkeys(notes_apres):
        if note not in notes_avant and (match := APPROXIMATION.match(note)):
            effets.append(("approximation", f"« {match[1]} » remplacé par « {match[2]} » (sens proche)"))
    n, m = longueur(avant), longueur(apres)
    if m > n:
        effets.append(("allongement", f"{n} → {m} mots"))
    if exclue in racines_de(apres):
        effets.append(("réapparition", f"{exclue} reste écrite : le traducteur la place sans passer par le lexique"))
    if not effets and apres != avant:
        effets.append(("à vérifier", f"sortie différente sans signalement ({n} → {m} mots) : une nuance a pu se perdre"))
    return effets


NATURES = {"intraduisible": "avec un mot devenu intraduisible", "approximation": "avec une nouvelle approximation",
           "allongement": "avec une traduction plus longue", "réapparition": "où la racine réapparaît",
           "à vérifier": "modifiées sans signalement"}
PLUS_DIFFICILE = {"intraduisible", "approximation", "allongement"}


def epreuve(originales, traducteur, exclue):
    """Retraduit sans la racine les phrases qui l'utilisent. originales : [(numéro, français)]."""
    resultats = []
    for numero, original in originales:
        avant, notes_avant = traducteur.traduire(original)
        if exclue not in racines_de(avant):
            continue
        with sans_racine(traducteur, exclue):
            apres, notes_apres = traducteur.traduire(original)
        resultats.append({"numero": numero, "original": original, "avant": avant, "apres": apres,
                          "effets": comparer(avant, notes_avant, apres, notes_apres, exclue)})
    return resultats


def accord(n, singulier, pluriel):
    return f"{n} {singulier if n < 2 else pluriel}"


def rapport_exclusion(texte, traducteur, exclues, limite=None):
    originales = list(enumerate(islice(phrases(texte), limite), 1))
    lignes = ["# Dépendance aux racines", "",
              f"{len(originales)} phrases lues. Une phrase retraduite sans signalement n'a pas forcément gardé "
              "son sens, et un mot intraduisible par le programme ne prouve pas que le huflanga ne peut pas "
              "l'exprimer.", ""]
    for exclue in exclues:
        resultats = epreuve(originales, traducteur, exclue)
        difficiles = [r for r in resultats if PLUS_DIFFICILE & {nature for nature, _ in r["effets"]}]
        lignes.extend([f"## {exclue} · {RACINES[exclue]['concept']}", "",
                       f"Cette racine apparaît dans {accord(len(resultats), 'phrase', 'phrases')}. "
                       + accord(len(difficiles), "devient plus difficile", "deviennent plus difficiles")
                       + " à traduire quand on la retire.", ""])
        if not resultats:
            lignes[-2:] = ["Aucune phrase de ce texte n'utilise cette racine.", ""]
            continue
        totaux = Counter(nature for r in resultats for nature in {n for n, _ in r["effets"]})
        lignes.extend(f"- {accord(totaux[nature], 'phrase', 'phrases')} {libelle}" for nature, libelle in NATURES.items() if totaux[nature])
        inchangees = [str(r["numero"]) for r in resultats if not r["effets"]]
        if inchangees:
            lignes.append(f"- {accord(len(inchangees), 'phrase identique', 'phrases identiques')} "
                          f"(n° {', '.join(inchangees)})")
        lignes.append("")
        for r in resultats:
            if not r["effets"]:
                continue
            lignes.extend([f"### Phrase {r['numero']} · {r['original']}", "",
                           f"- avec : {r['avant']}", f"- sans : {r['apres'] or '∅'}"])
            lignes.extend(f"- **{nature}** : {detail}" for nature, detail in r["effets"])
            lignes.append("")
    return "\n".join(lignes) + "\n"


def rapport(texte, traducteur, limite=None):
    usages = Counter()
    exemples_racines = defaultdict(list)
    signaux = Counter()
    exemples_signaux = defaultdict(list)
    details = []
    dans_approximation = Counter()
    nombre_phrases = 0
    avec_signaux = 0
    for numero, original in enumerate(islice(phrases(texte), limite), 1):
        traduction, notes = traducteur.traduire(original)
        if not traduction.strip():
            notes = [*notes, "Phrase sans sortie"]
        nombre_phrases += 1
        avec_signaux += bool(notes)
        racines = racines_de(traduction)
        usages.update(racines)
        exemple = (numero, original, traduction)
        for racine in sorted(racines):
            if len(exemples_racines[racine]) < EXEMPLES:
                exemples_racines[racine].append(exemple)
        groupes = defaultdict(list)
        for note in dict.fromkeys(notes):
            groupes[groupe_du_signal(note)].append(note)
        if any(type_signal == "Approximation" for type_signal, _ in groupes):
            dans_approximation.update(racines)
        for cle, messages in groupes.items():
            signaux[cle] += 1
            if len(exemples_signaux[cle]) < EXEMPLES:
                exemples_signaux[cle].append((exemple, messages))
        details.append((exemple, list(dict.fromkeys(notes))))

    lignes = [
        "# Audit de traduction huflanga", "",
        f"{nombre_phrases} phrases traduites · {avec_signaux} avec signalements · {len(usages)} racines repérées.",
        "",
        "Les signalements viennent du traducteur. Une phrase sans signalement peut encore perdre une nuance. "
        "Les comptes mesurent l'usage dans ce texte. Une occurrence ne prouve pas que la racine est irremplaçable.",
        "", "## Difficultés à examiner", "",
    ]
    if not signaux:
        lignes.extend(["Aucune difficulté signalée.", ""])
    for (categorie, mot), total in signaux.most_common():
        lignes.extend([f"### {categorie} · {mot} ({total} phrases)", ""])
        for (numero, original, traduction), messages in exemples_signaux[categorie, mot]:
            lignes.append(f"- Phrase {numero} · {original} → {traduction or '∅'}")
            lignes.extend(f"  - {message}" for message in messages)
        lignes.append("")

    lignes.extend(["## Racines par nombre de phrases", "",
                   "Le deuxième nombre indique les phrases où le traducteur a signalé une approximation, "
                   "qui peut concerner une autre partie de la phrase.", ""])
    for racine, total in sorted(usages.items(), key=lambda item: (-item[1], item[0])):
        sens = RACINES[racine]["concept"]
        lignes.extend([f"### {racine} · {sens} · {total} phrases", "",
                       f"{dans_approximation[racine]} avec approximation.", ""])
        lignes.extend(f"- Phrase {n} · {fr} → {lc}" for n, fr, lc in exemples_racines[racine])
        lignes.append("")

    lignes.extend(["## Traduction complète", ""])
    for (numero, original, traduction), notes in details:
        lignes.append(f"{numero}. {original} → {traduction or '∅'}")
        lignes.extend(f"   - {note}" for note in notes)
    return "\n".join(lignes) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("texte", help="fichier texte UTF-8, ou - pour lire l'entrée standard")
    parser.add_argument("-o", "--sortie", type=Path, help="chemin du rapport Markdown")
    parser.add_argument("--limite", type=int, help="nombre maximal de phrases à traduire")
    parser.add_argument("--sans-racine", action="append", default=[], metavar="RACINE",
                        help="mesurer la dépendance à cette racine (ex. kaki ou manger) ; répétable")
    args = parser.parse_args()
    try:
        exclues = [trouver_racine(nom) for nom in args.sans_racine]
    except ValueError as erreur:
        parser.error(str(erreur))
    if args.limite is not None and args.limite < 1:
        parser.error("--limite doit être positive")
    source = None if args.texte == "-" else Path(args.texte)
    if source is not None and args.sortie is not None and source.resolve() == args.sortie.resolve():
        parser.error("le rapport doit avoir un chemin différent du texte source")
    try:
        texte = sys.stdin.buffer.read().decode("utf-8-sig") if source is None else source.read_text(encoding="utf-8-sig")
        if not texte.strip():
            parser.error("le texte est vide")
        if exclues:
            resultat = rapport_exclusion(texte, Traducteur(), exclues, args.limite)
        else:
            resultat = rapport(texte, Traducteur(), args.limite)
        if args.sortie is None:
            sys.stdout.buffer.write(resultat.encode("utf-8"))
        else:
            args.sortie.write_text(resultat, encoding="utf-8")
            print(f"Rapport écrit dans {args.sortie}")
    except (OSError, UnicodeError) as erreur:
        parser.exit(1, f"{erreur}\n")


if __name__ == "__main__":
    main()
