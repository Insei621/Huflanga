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
from langue.lexique import chercher, classe, Voisins, norm, RACINES, LEX, INVERSE_CLASSE  # noqa: E402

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


# racines que les vecteurs rapprochent à tort de tout (« au sein de » rend « sein » institutionnel)
FAUX_AMIS = {"sein"}


class Compositeur:
    """Propose une composition « précision + tête » dont le sens combiné approche celui du mot.

    Comme « roi - homme + femme ≈ reine » : on cherche la paire de racines (a, b) dont la somme des vecteurs
    est la plus proche du mot ; b est la tête (même classe que le mot), a la précision placée devant.
    """
    def __init__(self, nlp):
        import numpy as np
        self.np = np
        self.mots, self.classes, vecs = [], [], []
        for r, info in RACINES.items():
            fr = info["fr"]
            if info["classe"] in ("nom", "verbe", "qualité") and " " not in fr and nlp.vocab[fr].has_vector                     and fr not in FAUX_AMIS:
                self.mots.append(fr)
                self.classes.append(info["classe"])
                vecs.append(nlp.vocab[fr].vector)
        m = np.array(vecs, dtype="float32")
        self.m = m / (np.linalg.norm(m, axis=1, keepdims=True) + 1e-9)
        self.nlp = nlp

    def proposer(self, mot, cl, n=3, voisins_max=25):
        np = self.np
        lex = self.nlp.vocab[mot]
        if not lex.has_vector:
            return []
        v = lex.vector / (np.linalg.norm(lex.vector) + 1e-9)
        sims = self.m @ v
        proches = [int(i) for i in np.argsort(-sims)[:voisins_max]]
        tetes = [i for i in proches if self.classes[i] == (cl if cl != "qualité" else "qualité")]
        if cl == "nom":
            tetes = [i for i in proches if self.classes[i] == "nom"]
        essais = []
        for b in tetes:
            for a in proches:
                if a == b:
                    continue
                somme = self.m[a] + self.m[b]
                score = float(somme @ v / (np.linalg.norm(somme) + 1e-9))
                if score > sims[b] + 0.02:                 # la précision doit apporter quelque chose
                    essais.append((score, f"{self.mots[a]}+{self.mots[b]}"))
        essais.sort(reverse=True)
        vus, out = set(), []
        for score, compo in essais:
            cle = (tuple(LEX[norm(p)] for p in compo.split("+")), cl)
            inverse = "+".join(reversed(compo.split("+")))
            if compo in vus or inverse in vus or cle in INVERSE_CLASSE:
                continue                                   # déjà proposée (même paire) ou prise par un autre mot
            vus.add(compo)
            out.append(compo)
            if len(out) >= n:
                break
        return out


def main():
    voulu = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    nlp = spacy.load("fr_core_news_lg")
    voisins = Voisins(nlp)
    compositeur = Compositeur(nlp)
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
            autres = ""
            if not source:                       # à composer : les meilleures paires de racines
                options = compositeur.proposer(lemme, cl)
                if options:
                    prop, source, autres = options[0], "composition proposée", " | ".join(options[1:])
            lignes.append({"rang": rang, "mot": lemme, "classe": cl, "genre": genre,
                           "proposition": prop, "source": source or "à composer", "similarite": f"{sim:.2f}",
                           "proche": v[0] if v else "", "autres": autres,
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
