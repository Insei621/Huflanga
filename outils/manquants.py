"""Trouve les mots français fréquents absents du lexique et propose des synonymes (étapes 1 et 2).

  py -3.13 outils/manquants.py            les 3000 mots manquants les plus fréquents
  py -3.13 outils/manquants.py 5000       un autre nombre

Rien n'est téléchargé : la fréquence vient de l'ordre des vecteurs du modèle spaCy fr_core_news_lg
(rangés du mot le plus courant au plus rare), et le sens proche des mêmes vecteurs.

Écrit langue/data/propositions.csv, à relire (tableur ou éditeur) :
  - colonne « proposition » : le mot du lexique proposé comme synonyme, ou vide (« à composer ») ;
  - colonne « decision » : mettre « o » pour accepter, ou écrire une autre composition
    (ex. « aller+outil »), ou laisser vide pour ignorer.
Puis : py -3.13 outils/integrer.py  (verse les lignes acceptées dans composes.csv, après vérification).
"""
import csv
import os
import sys

import spacy

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from langue.lexique import chercher, classe, Voisins, norm  # noqa: E402

CLASSE_DE = {"NOUN": "nom", "VERB": "verbe", "ADJ": "qualité", "ADV": "qualité"}
SEUIL_SYNONYME = 0.70      # au-dessus : synonyme probable ; en dessous : à composer
# mots de grammaire déjà rendus autrement (pouvoir, devoir, falloir = mode de la trame B…)
GRAMMAIRE = {"pouvoir", "devoir", "falloir", "être", "avoir", "aller", "faire", "dire", "ne", "pas", "car",
             "million", "milliard", "janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
             "septembre", "octobre", "novembre", "décembre"}   # les mois : wuji + rang (9e mois = septembre)


def derive(lemme, cl):
    """Nom ou adverbe dérivé d'un mot du lexique : rencontre <- rencontrer, utilisation <- utiliser,
    rapidement <- rapide. Toute racine peut être nom ou verbe : la traduction est alors exacte."""
    cands = []
    if cl == "nom":
        for suf, rempl in (("ation", "er"), ("ement", "er"), ("ment", "er"), ("age", "er"), ("ure", "er"),
                           ("ée", "er"), ("ition", "ir"), ("ission", "ettre"), ("ure", "ir"), ("", "r"),
                           ("e", "er"), ("", "er?"), ("", "ir?")):
            if lemme.endswith(suf) and len(lemme) - len(suf) >= 3:
                cands.append(lemme[: len(lemme) - len(suf)] + rempl if suf else lemme + rempl)
    # « ? » : nom nu + -er / -ir (saut <- sauter, mais aussi coup <- couper !) : moins sûr
    elif cl == "qualité" and lemme.endswith("ment"):
        base = lemme[:-4]                                    # rapidement -> rapide, lentement -> lente
        cands += [base, base[:-1] if base.endswith("e") else base]
        if base.endswith("ive"):
            cands.append(base[:-3] + "if")
        if base.endswith("euse"):
            cands.append(base[:-4] + "eux")
    for c in cands:
        doute = c.endswith("?")
        c = c.rstrip("?")
        if chercher(c) and classe(c) in ("verbe", "qualité") and c != lemme:
            return c, doute
    return None, False
SORTIE = os.path.join(RACINE, "langue", "data", "propositions.csv")


def main():
    voulu = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    nlp = spacy.load("fr_core_news_lg")
    voisins = Voisins(nlp)
    vec = nlp.vocab.vectors
    formes = [nlp.vocab.strings[k] for k, _ in sorted(vec.key2row.items(), key=lambda kr: kr[1])]
    # formes ordinaires seulement : minuscules, lettres (trait d'union permis), 3 lettres au moins
    formes = [f for f in formes if f.islower() and f.replace("-", "").isalpha() and len(f) >= 3]
    stop = nlp.Defaults.stop_words
    vus, lignes = set(), []
    lot = 4000
    for debut in range(0, len(formes), lot):
        paquet = formes[debut:debut + lot]
        for rang, doc in enumerate(nlp.pipe(paquet, batch_size=512), start=debut + 1):
            t = doc[0] if len(doc) == 1 else None
            if t is None or t.pos_ not in CLASSE_DE:
                continue
            lemme = norm(t.lemma_)
            if lemme in vus or lemme in stop or lemme in GRAMMAIRE or not lemme.replace("-", "").isalpha() \
                    or len(lemme) < 3:
                continue
            vus.add(lemme)
            if chercher(lemme) or chercher(t.text):
                continue                        # déjà dans le lexique
            cl = CLASSE_DE[t.pos_]
            genre = ("f" if "Fem" in t.morph.get("Gender") else "m") if cl == "nom" else ""
            prop, sim, source = "", 0.0, ""
            v = voisins.proche(lemme, seuil=0.0)
            base, doute = derive(lemme, cl)
            if base:
                prop, sim, source = base, 1.0, "dérivé ?" if doute else "dérivé"   # même racine, autre emploi
            elif v and classe(v[0]) == cl and v[1] >= SEUIL_SYNONYME:
                prop, sim, source = v[0], v[1], "sens proche"
            elif v:
                sim = v[1]
            lignes.append({"rang": rang, "mot": lemme, "classe": cl, "genre": genre,
                           "proposition": prop, "source": source or "à composer", "similarite": f"{sim:.2f}",
                           "proche": v[0] if v else "",
                           "decision": ""})
            if len(lignes) >= voulu:
                break
        print(f"  {min(debut + lot, len(formes))} formes lues, {len(lignes)} mots manquants trouvés", flush=True)
        if len(lignes) >= voulu:
            break
    with open(SORTIE, "w", encoding="utf-8-sig", newline="") as f:      # -sig : accents lisibles dans Excel
        w = csv.DictWriter(f, fieldnames=list(lignes[0]))
        w.writeheader()
        w.writerows(lignes)
    der = sum(1 for l in lignes if l["source"].startswith("dérivé"))
    syn = sum(1 for l in lignes if l["source"] == "sens proche")
    print(f"\nok : langue/data/propositions.csv — {len(lignes)} mots manquants : {der} dérivés (sûrs), "
          f"{syn} synonymes par le sens (à vérifier), {len(lignes) - der - syn} à composer")
    par_classe = {}
    for l in lignes:
        par_classe[l["classe"]] = par_classe.get(l["classe"], 0) + 1
    print("   par classe :", par_classe)


if __name__ == "__main__":
    main()
