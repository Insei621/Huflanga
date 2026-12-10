"""Faire composer les mots manquants par ChatGPT (ou tout autre chatbot), à la main, par paquets.

Même travail que outils/nuit.py, mais le modèle est un chat en ligne : on copie-colle.

  py -3.13 outils/chatgpt.py exporter               consigne + paquets de 60 mots dans chatgpt/
  py -3.13 outils/chatgpt.py exporter --taille 40   paquets plus petits
  py -3.13 outils/chatgpt.py importer reponse.json  vérifie la réponse collée et remplit la colonne « ia »

Garde-fous :
- rien n'entre dans le lexique : les réponses vont dans les colonnes « ia » / « ia_explication » de
  propositions.csv, comme pour nuit.py ; l'intégration reste outils/integrer.py, après relecture ;
- chaque composition passe par la même vérification que nuit.py (mots de la liste, tête de la bonne classe,
  composition libre) ; les refusées sont écrites dans chatgpt/a_corriger.txt, prêtes à recoller ;
- un mot déjà rempli (ia ou decision) n'est jamais écrasé ;
- l'écriture de propositions.csv se fait d'un coup (fichier temporaire puis remplacement).
"""
import argparse
import json
import os
import re
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
sys.path.insert(0, os.path.join(RACINE, "outils"))
import nuit  # noqa: E402
from langue.lexique import norm  # noqa: E402

DOSSIER = os.path.join(RACINE, "chatgpt")


def en_attente(lignes):
    return sorted((l for l in lignes if l["source"] in nuit.A_TRAITER and not l["ia"] and not l.get("decision")),
                  key=lambda l: int(l["rang"]))


def exporter(taille):
    os.makedirs(DOSSIER, exist_ok=True)
    for f in os.listdir(DOSSIER):
        if f.startswith("paquet_"):
            os.remove(os.path.join(DOSSIER, f))
    consigne = nuit.consigne() + """

Je vais t'envoyer les mots par paquets. Pour chaque paquet, réponds UNIQUEMENT par le JSON, dans un bloc de code,
sans rien avant ni après. Traite tous les mots du paquet, dans l'ordre. N'invente aucun mot hors des listes.
Pour ce premier message, réponds seulement « prêt »."""
    with open(os.path.join(DOSSIER, "consigne.txt"), "w", encoding="utf-8") as f:
        f.write(consigne)
    attente = en_attente(nuit.lire())
    paquets = [attente[i:i + taille] for i in range(0, len(attente), taille)]
    for n, p in enumerate(paquets, 1):
        with open(os.path.join(DOSSIER, f"paquet_{n:03}.txt"), "w", encoding="utf-8") as f:
            f.write("Compose ces mots :\n" + "\n".join(f"- {l['mot']} ({l['classe']})" for l in p))
    print(f"{len(attente)} mots en attente -> {len(paquets)} paquets de {taille} dans {DOSSIER}")
    print("1. colle consigne.txt dans une nouvelle conversation ; 2. colle les paquets un par un ;")
    print("3. enregistre chaque réponse (ex. reponse_001.json) et lance : outils/chatgpt.py importer reponse_001.json")


def extraire(texte):
    """Tous les objets {"mots": [...]} du texte collé (blocs de code, texte autour, plusieurs blocs)."""
    mots, dec, i = [], json.JSONDecoder(), 0
    while (i := texte.find("{", i)) != -1:
        try:
            obj, fin = dec.raw_decode(texte, i)
        except json.JSONDecodeError:
            i += 1
            continue
        if isinstance(obj, dict) and isinstance(obj.get("mots"), list):
            mots += obj["mots"]
        i = fin
    return mots


def importer(chemin):
    with open(chemin, encoding="utf-8") as f:
        reponses = extraire(f.read())
    if not reponses:
        sys.exit("aucun JSON {\"mots\": [...]} trouvé dans " + chemin)
    lignes = nuit.lire()
    par_mot = {norm(l["mot"]): l for l in lignes}
    ok, refus, ignores = 0, [], []
    for r in reponses:
        l = par_mot.get(norm(str(r.get("mot", ""))))
        if l is None or l["ia"] or l.get("decision"):
            ignores.append(str(r.get("mot", "?")))
            continue
        parties = r.get("parties") or re.split(r"\s*\+\s*", r.get("composition", ""))
        compo = "+".join(p.strip() for p in parties if p and p.strip())
        err = nuit.verifier(l["mot"], compo, l["classe"])
        if err:
            refus.append((l, compo, err))
            continue
        l["ia"] = compo
        l["ia_explication"] = (r.get("sens", "") + " — " + r.get("explication", "")).strip(" —") + " [chatgpt]"
        ok += 1
    if ok:
        nuit.ecrire(lignes)
    print(f"{ok} compositions acceptées, {len(refus)} refusées, {len(ignores)} ignorées (inconnues ou déjà remplies)")
    if refus:
        txt = "Ces compositions ne respectent pas les règles. Corrige-les (même format JSON) :\n" + "\n".join(
            f"- {l['mot']} ({l['classe']}) : tu as proposé « {c or '—'} », {e}" for l, c, e in refus)
        out = os.path.join(DOSSIER, "a_corriger.txt")
        os.makedirs(DOSSIER, exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(txt)
        print(f"message de correction prêt à coller : {out}")
    reste = len(en_attente(lignes))
    print(f"{reste} mots encore en attente")


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    e = sp.add_parser("exporter")
    e.add_argument("--taille", type=int, default=60)
    i = sp.add_parser("importer")
    i.add_argument("fichier")
    a = ap.parse_args()
    exporter(a.taille) if a.cmd == "exporter" else importer(a.fichier)


if __name__ == "__main__":
    main()
