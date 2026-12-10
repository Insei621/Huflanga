"""Traduit les textes du dossier textes/, propose des mots à ajouter et applique tes choix, hors ligne.

    python outils/analyser_textes.py              analyse les textes
    python outils/analyser_textes.py --integrer   ajoute au dictionnaire les mots acceptés

Pose des fichiers .txt ou .md dans textes/. Dans resultats/ :
  bilan.md          les mots qui manquent et l'usage des racines, tous textes confondus
  a_decider.csv     les mots proposés : colonne « decision » = o (oui), n (non),
                    ou une autre composition (ex. sang+couler)
  traductions/      chaque texte traduit, phrase par phrase
L'analyse ne modifie pas le dictionnaire. Seul --integrer le fait, après une sauvegarde.
"""
import argparse
import csv
import re
import shutil
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

RACINE_PROJET = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE_PROJET))
sys.path.insert(0, str(RACINE_PROJET / "outils"))

import obsidian  # noqa: E402
from audit_traduction import TROU, groupe_du_signal, phrases, racines_de  # noqa: E402
from integrer import developper, verifier  # noqa: E402
from langue.lexique import COMPOSES, LEX, RACINES, chercher, norm  # noqa: E402
from langue.traducteur import CORREL, NEG, PRONOMS, Traducteur, formes  # noqa: E402
from manquants import CLASSE_DE, Compositeur  # noqa: E402

DONNEES = RACINE_PROJET / "langue" / "data"
COLONNES = ["mot", "composition", "classe", "genre", "decision", "origine", "phrases", "exemple"]
SEUIL = 0.60            # sous ce score, aucune paire de racines n'approche vraiment le sens
NON = {"n", "non"}
OUI = {"o", "oui", "x"}


def lire(chemin):
    octets = chemin.read_bytes()
    try:
        return octets.decode("utf-8-sig")
    except UnicodeDecodeError:
        return octets.decode("cp1252")      # ancien Bloc-notes de Windows


def lire_csv(chemin):
    """CSV séparé par « ; » ou « , », tel qu'enregistré par Excel ou un éditeur."""
    if not chemin.exists():
        return []
    texte = lire(chemin)
    separateur = ";" if ";" in texte.split("\n", 1)[0] else ","
    return list(csv.DictReader(texte.splitlines(), delimiter=separateur))


def ecrire_decisions(chemin, lignes):
    with open(chemin, "w", encoding="utf-8-sig", newline="") as f:      # -sig : accents lisibles dans Excel
        w = csv.DictWriter(f, fieldnames=COLONNES, delimiter=";", extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(lignes)


def valide(mot, composition, classe_):
    return bool(composition) and verifier(mot, composition, classe_, set(), {})[0] is not None


class Conseiller:
    """Pour un mot qui manque : que proposer, et pourquoi."""
    def __init__(self, nlp):
        self.nlp = nlp
        self.compositeur = Compositeur(nlp)
        self.relus = {}                 # plusieurs idées possibles par mot : la première libre
        for l in lire_csv(DONNEES / "composes_proposes.csv"):
            if valide(l["mot"], l["composition"], l["classe"]):
                self.relus.setdefault(norm(l["mot"]), l)
        self.anciennes = {norm(l["mot"]): l for l in lire_csv(DONNEES / "propositions.csv")}

    def nature(self, mot, exemple):
        """(classe, genre) du mot dans sa phrase ; classe None pour la grammaire et les noms propres."""
        for t in self.nlp(exemple):
            if mot in (t.lemma_.casefold(), t.text.casefold()):
                classe_ = CLASSE_DE.get(t.pos_)
                genre = ("f" if "Fem" in t.morph.get("Gender") else "m") if classe_ == "nom" else ""
                return classe_, genre
        return "nom", "m"

    def score(self, mot, composition):
        vocab = self.nlp.vocab
        somme = sum(vocab[p].vector / (vocab[p].vector_norm + 1e-9) for p in composition.split("+"))
        v = vocab[mot].vector
        return float(somme @ v / ((somme @ somme) ** 0.5 * vocab[mot].vector_norm + 1e-9))

    def defaut_du_traducteur(self, mot, classe_):
        """Mot que le traducteur aurait dû rendre : déjà au lexique, grammatical, forme conjuguée ou mal découpé."""
        return bool(chercher(mot) or chercher(f"se {mot}") or mot in PRONOMS or mot in CORREL or mot in NEG
                    or (mot in formes() and mot not in self.anciennes)       # « écoutons » ; pas « place »
                    or (classe_ == "verbe" and not mot.endswith(("er", "ir", "re")))        # « sonn »
                    or not self.nlp.vocab[mot].has_vector)

    def conseil(self, mot, exemple, nombre):
        """(diagnostic, composition ou "", classe, genre)."""
        classe_, genre = self.nature(mot, exemple)
        tronque = f"{mot}e" in formes() and not re.search(rf"\b{re.escape(mot)}s?\b", exemple, re.I)    # « sonn »
        if tronque or self.defaut_du_traducteur(mot, classe_):
            return "erreur du traducteur", "", classe_, genre
        if relu := self.relus.get(mot):
            return "composé proposé par Claude", relu["composition"], relu["classe"], relu["genre"]
        if classe_ is None:
            return "mot de grammaire ou nom propre : à vérifier", "", classe_, genre
        ancienne = self.anciennes.get(mot, {})
        if ancienne.get("source") == "dérivé" and valide(mot, ancienne.get("proposition"), classe_):
            return "dérivé d'un mot existant", ancienne["proposition"], classe_, genre
        # les idées automatiques sont trop souvent fausses pour être acceptées d'un « o » : à recopier
        options = [c for c in self.compositeur.proposer(mot, classe_) if valide(mot, c, classe_)]
        idee = f" (idée automatique : {options[0]})" if options else ""
        if (not options or self.score(mot, options[0]) < SEUIL) and nombre >= 2:
            return "à composer, ou nouvelle racine si rien ne convient" + idee, "", classe_, genre
        return "à composer" + idee, "", classe_, genre


def preparer_decisions(chemin, conseiller, manques, exemples):
    """Écrit a_decider.csv sans perdre les réponses déjà données. Renvoie les diagnostics."""
    reponses = {norm(l["mot"]): l for l in lire_csv(chemin) if (l.get("decision") or "").strip()}
    lignes, diagnostics = {}, {}
    for mot, nombre in sorted(manques.items(), key=lambda x: (-x[1], x[0])):
        diagnostic, composition, classe_, genre = conseiller.conseil(mot, exemples[mot], nombre)
        diagnostics[mot] = (diagnostic, composition)
        if classe_ and not diagnostic.startswith("erreur"):
            lignes[mot] = {"mot": mot, "composition": composition, "classe": classe_, "genre": genre,
                           "origine": f"tes textes : {diagnostic}", "phrases": nombre, "exemple": exemples[mot]}
    for mot, l in conseiller.relus.items():
        if mot not in lignes:
            lignes[mot] = {**l, "origine": "pour employer une racine peu utilisée"}
    for mot, ancienne in reponses.items():
        if mot in lignes:
            lignes[mot]["decision"] = ancienne["decision"]
            if ancienne["composition"]:
                lignes[mot]["composition"] = ancienne["composition"]
        elif not chercher(mot):
            lignes[mot] = ancienne
    ecrire_decisions(chemin, lignes.values())
    return diagnostics


def integrer_choix(chemin, composes=DONNEES / "composes.csv", sauvegardes=None):
    """Ajoute à composes.csv les lignes acceptées. Renvoie (mots ajoutés, problèmes)."""
    lignes = lire_csv(chemin)
    ajouts, problemes, mots, cles, restantes = [], [], set(), {}, []
    for l in lignes:
        decision = (l.get("decision") or "").strip()
        if not decision or decision.lower() in NON:
            restantes.append(l)
            continue
        composition = l["composition"] if decision.lower() in OUI else decision
        cle, probleme = verifier(l["mot"], composition, l["classe"], mots, cles) if composition \
            else (None, "aucune composition proposée : écris-en une dans « decision »")
        if cle is None:
            problemes.append(f"{l['mot']} = {composition} : {probleme}")
            restantes.append(l)
            continue
        mots.add(norm(l["mot"]))
        cles[cle] = l["mot"]
        ajouts.append([l["mot"], developper(cle), l["classe"], l["genre"], "textes"])
    if ajouts:
        sauvegardes = sauvegardes or chemin.parent / "sauvegardes"
        sauvegardes.mkdir(parents=True, exist_ok=True)
        shutil.copy2(composes, sauvegardes / f"composes_{datetime.now():%Y%m%d_%H%M%S}.csv")
        contenu = composes.read_text(encoding="utf-8")
        with open(composes, "a", encoding="utf-8", newline="") as f:
            if not contenu.endswith("\n"):
                f.write("\n")
            csv.writer(f, lineterminator="\n").writerows(ajouts)
        ecrire_decisions(chemin, restantes)
    return [a[0] for a in ajouts], problemes


def bilan(fichiers, traducteur, sortie):
    manques, remplacants, exemples = Counter(), {}, {}
    usages = Counter()
    total = 0
    (sortie / "traductions").mkdir(parents=True, exist_ok=True)
    for chemin in fichiers:
        print(f"Traduction de {chemin.name}…", flush=True)
        lignes = [f"# {chemin.name}", ""]
        for original in phrases(lire(chemin)):
            traduction, notes = traducteur.traduire(original)
            total += 1
            usages.update(racines_de(traduction))
            mots = {mot.casefold() for mot in TROU.findall(traduction)}
            for note in notes:
                nature, mot = groupe_du_signal(note)
                if nature in ("Approximation", "Absent"):
                    mots.add(mot)
                    if nature == "Approximation":
                        remplacants[mot] = note.split("rendu par « ")[1].split(" »")[0]
            mots = {m for m in mots if any(c.isalpha() for c in m)}     # « - » : mot mal découpé
            manques.update(mots)
            for mot in mots:
                exemples.setdefault(mot, original)
            lignes.extend([original, f"→ {traduction or '∅'}", *[f"  ! {note}" for note in notes], ""])
        (sortie / "traductions" / f"{chemin.name}.md").write_text("\n".join(lignes), encoding="utf-8")

    diagnostics = preparer_decisions(sortie / "a_decider.csv", Conseiller(traducteur.nlp), manques, exemples)
    composes = Counter(r for c in COMPOSES.values() for r in set(c["parties"]) if r in RACINES)
    # les mots de grammaire n'ont pas vocation à former des composés
    orphelines = [r for r, i in RACINES.items() if not composes[r] and i["classe"] not in ("outil", "corrélatif")]

    def liste(racines):
        return ", ".join(f"{RACINES[r]['fr']} ({r})" for r in racines) or "aucune"

    lignes = ["# Bilan", "", f"{len(fichiers)} fichiers, {total} phrases. "
              f"{len(orphelines)} racines de sens ne forment aucun mot.", "",
              "## 1. Mots qui manquent", "",
              "Les plus fréquents d'abord. Réponds dans a_decider.csv.", "",
              "| Mot français | Phrases | Rendu par | Que faire | Composition proposée | Exemple |",
              "| --- | --- | --- | --- | --- | --- |"]
    for mot, nombre in sorted(manques.items(), key=lambda x: (-x[1], x[0])):
        diagnostic, composition = diagnostics[mot]
        exemple = exemples[mot].replace("|", "/")
        lignes.append(f"| {mot} | {nombre} | {remplacants.get(mot, '(rien)')} | {diagnostic} "
                      f"| {composition} | {exemple} |")
    utiles = sorted((r for r in orphelines if usages[r]), key=lambda r: -usages[r])
    inutiles = [r for r in orphelines if not usages[r]]
    lignes.extend(["", "## 2. Racines orphelines mais employées dans tes textes (à garder)", "",
                   "Aucun mot composé ne les utilise : cherche quels mots pourraient être construits avec elles.", "",
                   liste(utiles), "",
                   "## 3. Racines orphelines et absentes de tes textes (à examiner)", "",
                   "Absentes de ces textes ne veut pas dire inutiles : plus tu mets de textes variés, "
                   "plus cette liste est fiable.", "", liste(inutiles), "",
                   "## 4. Les 30 racines les plus employées dans tes textes", "",
                   "| Racine | Sens | Phrases | Mots du dictionnaire qui l'utilisent |", "| --- | --- | --- | --- |"])
    lignes.extend(f"| {r} | {RACINES[r]['fr']} | {n} | {composes[r]} |" for r, n in usages.most_common(30))
    (sortie / "bilan.md").write_text("\n".join(lignes) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--textes", type=Path, default=RACINE_PROJET / "textes")
    parser.add_argument("--resultats", type=Path, default=RACINE_PROJET / "resultats")
    parser.add_argument("--integrer", action="store_true", help="ajoute au dictionnaire les mots acceptés")
    args = parser.parse_args()
    decisions = args.resultats / "a_decider.csv"
    try:
        if args.integrer:
            if not decisions.exists():
                parser.exit(1, "Lance d'abord l'analyse : a_decider.csv n'existe pas encore.\n")
            ajoutes, problemes = integrer_choix(decisions)
            for probleme in problemes:
                print(f"  ✗ {probleme}")
            print(f"{len(ajoutes)} mots ajoutés au dictionnaire" + (f" : {', '.join(ajoutes)}" if ajoutes else ""))
            if ajoutes:
                obsidian.synchroniser(RACINE_PROJET / "Huflanga", obsidian.notes_du_lexique())
                print("Graphe Obsidian mis à jour. Relance l'analyse pour actualiser le bilan.")
            return
        args.textes.mkdir(parents=True, exist_ok=True)
        fichiers = sorted(f for f in args.textes.rglob("*") if f.is_file() and f.suffix.lower() in (".txt", ".md"))
        if not fichiers:
            parser.exit(1, f"Aucun fichier .txt ou .md dans {args.textes}\n")
        bilan(fichiers, Traducteur(), args.resultats)
        print(f"Terminé : ouvre {args.resultats / 'bilan.md'} puis {decisions}")
    except PermissionError as erreur:
        parser.exit(1, f"Fichier verrouillé (ferme-le dans Excel puis recommence) : {erreur.filename}\n")


if __name__ == "__main__":
    main()
