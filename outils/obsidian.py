"""Génère un graphe de notes pour le lexique huflanga.

    python outils/obsidian.py
    python outils/obsidian.py "C:/Mon coffre/Huflanga"
    python outils/obsidian.py --essai

Sans argument, les notes sont générées dans Huflanga/ à la racine du projet.
"""

import argparse
import csv
import re
import sys
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
from urllib.parse import quote


RACINE_PROJET = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE_PROJET))

from langue.lexique import LEX, PARTICULES, RACINES, norm  # noqa: E402

 
MARQUE = "<!-- Note générée par outils/obsidian.py. -->"


def noms_de_notes(mots):
    """Construit des noms lisibles, valides sous Windows et uniques sans tenir compte de la casse."""
    noms = {}
    utilises = set()
    for mot in sorted(set(mots), key=lambda mot: (norm(mot), mot)):
        base = re.sub(r'[<>:"/\\|?*\[\]#^\x00-\x1f]', " ", mot)
        base = " ".join(base.split()).strip(". ")[:100].rstrip(". ") or "mot"
        if re.fullmatch(r"CON|PRN|AUX|NUL|COM[1-9¹²³]|LPT[1-9¹²³]", base.split(".")[0], re.I):
            base = f"Mot {base}"
        nom = base
        if norm(nom) in utilises:
            nom = f"{base} ({sha256(mot.encode()).hexdigest()[:12]})"
        utilises.add(norm(nom))
        noms[mot] = f"{nom}.md"
    return noms


def lien_racine(racine, libelle, fichiers):
    libelle = re.sub(r"([\\\[\]])", r"\\\1", libelle)
    return f"[{libelle}](../Racines/{quote(fichiers[racine])})"


def notes_du_lexique():
    with (RACINE_PROJET / "langue/data/composes.csv").open(encoding="utf-8-sig", newline="") as fichier:
        # La dernière ligne d'un même mot est celle retenue par le dictionnaire.
        entrees = {norm(ligne["mot"]): ligne for ligne in csv.DictReader(fichier)}
    entrees = [ligne for mot, ligne in sorted(entrees.items()) if mot not in LEX]
    fichiers_racines = noms_de_notes(RACINES)
    fichiers_mots = noms_de_notes(ligne["mot"] for ligne in entrees)
    usages = defaultdict(set)
    notes = {}
    for ligne in entrees:
        mot = ligne["mot"]
        composition = []
        inconnus = []
        racines = set()
        for element in map(str.strip, ligne["composition"].split("+")):
            racine = LEX.get(norm(element))
            if element in PARTICULES:
                composition.append(f"`{element}`")
            elif racine:
                composition.append(lien_racine(racine, element, fichiers_racines))
                racines.add(racine)
            else:
                nom = element or "élément vide"
                composition.append(nom)
                inconnus.append(nom)

        lignes = [MARQUE, "", f"# {mot}", "", f"Classe : {ligne['classe']}", "",
                  "**Composition** " + " + ".join(composition)]
        if ligne.get("source"):
            lignes.extend(["", f"Source : {ligne['source']}"])
        if inconnus:
            lignes.extend(["", "Éléments inconnus du dictionnaire : " + ", ".join(inconnus)])
        else:
            for racine in racines:
                usages[racine].add(mot)
        notes[Path("Mots") / fichiers_mots[mot]] = "\n".join(lignes) + "\n"

    for racine, info in RACINES.items():
        mots = sorted(usages[racine], key=norm)
        lignes = [MARQUE, "", f"# {racine}", "", f"**Sens** {info['concept']}",
                  f"**Classe** {info['classe']}", "", f"**Emplois reconnus ({len(mots)})**"]
        if mots:
            lignes.extend(["", ", ".join(mots)])
        notes[Path("Racines") / fichiers_racines[racine]] = "\n".join(lignes) + "\n"
    return notes


def synchroniser(dossier, notes):
    # Les fichiers personnels peuvent cohabiter avec les notes générées.
    anciennes = {}
    for categorie in ("Racines", "Mots"):
        sous_dossier = dossier / categorie
        if sous_dossier.is_symlink():
            raise OSError(f"Le dossier des notes est un lien symbolique : {sous_dossier}")
        for chemin in sous_dossier.glob("*.md"):
            if chemin.is_symlink():
                continue
            with chemin.open(encoding="utf-8-sig") as fichier:
                if fichier.readline().strip() == MARQUE:
                    anciennes[chemin.relative_to(dossier)] = chemin
    for relatif in notes:
        chemin = dossier / relatif
        if chemin.is_symlink() or (chemin.exists() and relatif not in anciennes):
            raise FileExistsError(f"Le fichier existe déjà et n'est pas une note générée : {chemin}")
    for relatif, contenu in notes.items():
        chemin = dossier / relatif
        chemin.parent.mkdir(parents=True, exist_ok=True)
        if relatif not in anciennes or chemin.read_text(encoding="utf-8") != contenu:
            chemin.write_text(contenu, encoding="utf-8", newline="\n")
    for relatif in anciennes.keys() - notes.keys():
        anciennes[relatif].unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("dossier", nargs="?", type=Path, default=RACINE_PROJET / "Huflanga",
                        help="dossier des notes, par défaut Huflanga/ dans le projet")
    parser.add_argument("--essai", action="store_true", help="compte les notes sans écrire de fichiers")
    args = parser.parse_args()
    notes = notes_du_lexique()
    racines = sum(chemin.parent.name == "Racines" for chemin in notes)
    print(f"{racines} notes de racines et {len(notes) - racines} notes de mots")
    if not args.essai:
        try:
            synchroniser(args.dossier.expanduser(), notes)
        except OSError as erreur:
            parser.exit(1, f"{erreur}\n")
        print(f"Graphe mis à jour dans {args.dossier}")


if __name__ == "__main__":
    main()
