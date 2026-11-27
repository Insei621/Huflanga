"""Verse dans langue/data/composes.csv les propositions acceptées de langue/data/propositions.csv.

  py -3.13 outils/integrer.py              lignes dont la colonne « decision » est remplie
  py -3.13 outils/integrer.py --derives    accepte en plus tous les « dérivé » sûrs (pas les « dérivé ? »)
  py -3.13 outils/integrer.py --essai      montre ce qui serait ajouté, sans rien écrire

Colonne « decision » :  o            -> accepter la proposition telle quelle
                        aller+outil  -> une autre composition (mots du lexique séparés par +)
                        (vide)       -> ne rien faire pour l'instant
Chaque ligne est vérifiée (mots du lexique, mot absent, composition libre) avant d'être ajoutée ;
les lignes ajoutées sortent de propositions.csv. Ensuite : outils/construire.py et outils/page_exemples.py.
"""
import csv
import os
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from langue.lexique import LEX, COMPOSES, PARTICULES, INVERSE_CLASSE, norm  # noqa: E402

PROPOSITIONS = os.path.join(RACINE, "langue", "data", "propositions.csv")
COMPOSES_CSV = os.path.join(RACINE, "langue", "data", "composes.csv")


def verifier(mot, compo, classe_, deja_mots, deja_cles):
    racines = []
    for p in (x.strip() for x in compo.split("+")):
        if p in PARTICULES:
            racines.append(p)
        elif norm(p) in LEX:
            racines.append(LEX[norm(p)])
        elif norm(p) in COMPOSES:
            racines.extend(COMPOSES[norm(p)]["parties"])          # mot composé : on reprend sa composition
        else:
            return None, f"« {p} » n'est pas dans le lexique"
    m = norm(mot)
    if m in LEX or m in COMPOSES or m in deja_mots:
        return None, "déjà dans le lexique"
    cle = (tuple(racines), classe_)
    if len(racines) > 1 and (cle in INVERSE_CLASSE or cle in deja_cles):
        return None, f"composition déjà prise par « {INVERSE_CLASSE.get(cle) or deja_cles[cle]} »"
    return cle, ""


def main():
    essai, derives = "--essai" in sys.argv, "--derives" in sys.argv
    with open(PROPOSITIONS, encoding="utf-8-sig") as f:
        lignes = list(csv.DictReader(f))
    gardees, ajouts, deja_mots, deja_cles = [], [], set(), {}
    for l in lignes:
        dec = (l.get("decision") or "").strip()
        if not dec and derives and l["source"] == "dérivé":
            dec = "o"
        if not dec:
            gardees.append(l)
            continue
        compo = l["proposition"] if dec.lower() in ("o", "oui", "x") else dec
        if not compo:
            print(f"  ✗ {l['mot']} : « o » mais aucune proposition ; écris une composition")
            gardees.append(l)
            continue
        cle, probleme = verifier(l["mot"], compo, l["classe"], deja_mots, deja_cles)
        if probleme:
            print(f"  ✗ {l['mot']} = {compo} : {probleme}")
            gardees.append(l)
            continue
        deja_mots.add(norm(l["mot"]))
        deja_cles[cle] = l["mot"]
        ajouts.append((l["mot"], compo, l["classe"], l["genre"]))
    print(f"{len(ajouts)} mots à ajouter, {len(gardees)} restent à relire")
    for a in ajouts[:15]:
        print("  +", ",".join(a))
    if essai or not ajouts:
        return
    with open(COMPOSES_CSV, "a", encoding="utf-8", newline="") as f:
        for a in ajouts:
            f.write(",".join(a) + "\n")
    with open(PROPOSITIONS, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(lignes[0]))
        w.writeheader()
        w.writerows(gardees)
    print("ok : ajoutés à langue/data/composes.csv ; lance outils/construire.py et outils/page_exemples.py")


if __name__ == "__main__":
    main()
