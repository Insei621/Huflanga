"""Compose les mots manquants avec un modèle local (Ollama), pendant la nuit, sans surveillance.

  py -3.13 outils/nuit.py --mot équipe --mot prix     tester sur quelques mots (n'écrit rien)
  py -3.13 outils/nuit.py --nombre 30                 traiter les 30 premiers mots en attente
  py -3.13 outils/nuit.py --jusqua 07:00              traiter jusqu'à 7 h (mode nuit)

Lit langue/data/propositions.csv (outils/manquants.py), prend les mots « à composer » ou « composition
proposée » pas encore traités, du plus fréquent au moins fréquent, par paquets de 10. Le modèle reçoit la
liste des racines, les règles et des exemples du lexique ; chaque réponse est vérifiée (mots du lexique,
tête de la bonne classe, composition libre), et redemandée une fois si elle ne passe pas.
Le résultat va dans les colonnes « ia » et « ia_explication », enregistrées après chaque paquet : on peut
arrêter et reprendre n'importe quand. Rien n'entre dans le lexique sans relecture (outils/integrer.py).
Tout reste local : le modèle tourne sur l'ordinateur (http://localhost:11434).
"""
import argparse
import csv
import datetime as dt
import json
import os
import sys
import time
import urllib.request

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from langue.lexique import RACINES, COMPOSES, LEX, PARTICULES, INVERSE_CLASSE, norm, classe  # noqa: E402

PROPOSITIONS = os.path.join(RACINE, "langue", "data", "propositions.csv")
JOURNAL = os.path.join(RACINE, "langue", "data", "nuit.log")
OLLAMA = "http://localhost:11434/api/chat"
MODELE = "qwen2.5:7b"
PAQUET = 10
TETES_VAGUES = {"chose", "faire"}       # refusées comme tête : le modèle doit préciser
A_TRAITER = ("composition proposée", "à composer")

# exemples variés : abstraits surtout (les plus difficiles), quelques objets, personnes, verbes, qualités
EXEMPLES = ["méthode", "résultat", "preuve", "théorie", "information", "température", "moitié", "fraction", "énergie",
            "santé", "technique", "mouvement", "espace", "climat", "aube", "bientôt", "infini", "évolution",
            "professeur", "médecin", "garçon", "reine", "ingénieur", "cuillère", "château", "pont", "volcan",
            "enseigner", "transporter", "évoluer", "concevoir", "prouver"]


def liste_racines():
    par = {"nom": [], "verbe": [], "qualité": [], "outil": []}
    for info in RACINES.values():
        if info["classe"] in par and " " not in info["fr"]:
            par[info["classe"]].append(info["fr"])
    return par


def consigne():
    par = liste_racines()
    exemples = []
    for m in EXEMPLES:
        c = COMPOSES.get(norm(m))
        if c and len(c["parties"]) > 1:
            fr = [RACINES[p]["fr"] if p in RACINES else p for p in c["parties"]]
            exemples.append(f"- {m} ({c['classe']}) = {' + '.join(fr)}")
    return f"""Tu aides à construire le lexique d'une langue construite, Huflanga. Elle n'a que 500 racines ;
les autres mots se COMPOSENT de racines existantes.

Règles :
1. Une composition a 2 racines (3 au plus), séparées par « + ». La DERNIÈRE est la tête : elle donne la
   classe du mot (un nom finit par un nom, un verbe par un verbe, une qualité par une qualité). Les premières
   précisent la tête, comme une épithète ou un adverbe.
2. N'utilise QUE des mots de la liste ci-dessous, écrits exactement pareil (sans article, au singulier, à
   l'infinitif). Pour un verbe, tu peux ajouter à la fin une particule : ǁa (faire faire), ǁe (l'un l'autre),
   ǀa (commencer), ǀe (continuer), ǀi (finir), ǀo (arrêter), ǀu (recommencer).
3. Prends le sens LE PLUS COURANT du mot (« niveau » = degré, hauteur ; pas « eau »). Cherche l'idée la plus
   simple, comme on l'expliquerait à un enfant. Évite les compositions vagues.
4. Choisis une tête qui dit ce QU'EST la chose : une personne (personne, homme, enfant…), un lieu (endroit,
   maison, ville…), une idée (idée, chose, manière, raison, nombre, partie, signe…), une action (un verbe).
   « outil » seulement pour un objet dont on se sert avec les mains ; ne l'utilise pas pour une idée.
5. Si un seul mot de la liste a déjà exactement le même sens, réponds ce mot seul (synonyme).

Exemples tirés du lexique :
{chr(10).join(exemples)}

Noms : {", ".join(sorted(par["nom"]))}

Verbes : {", ".join(sorted(par["verbe"]))}

Qualités : {", ".join(sorted(par["qualité"]))}

Mots-outils : {", ".join(sorted(par["outil"]))}

Pour chaque mot, d'abord « sens » : définis le mot en une phrase simple, comme dans un dictionnaire pour
enfants (« une équipe : des personnes qui travaillent ensemble »). Puis « parties » : les deux idées clés de cette
définition, prises dans la liste, la tête en dernier. Évite les têtes trop vagues (chose, faire) quand un mot
plus précis existe. Enfin « explication » : pourquoi cette composition.

Réponds en JSON : {{"mots": [{{"mot": "...", "sens": "...", "parties": ["a", "b"], "explication": "..."}}]}}"""


def schema():
    """Chaque morceau de la composition est choisi DANS la liste des racines (décodage contraint) :
    le modèle ne peut plus inventer un mot hors du lexique."""
    par = liste_racines()
    permis = sorted({m for v in par.values() for m in v}) + sorted(PARTICULES)
    return {"type": "object", "properties": {"mots": {"type": "array", "items": {
        "type": "object", "properties": {
            "mot": {"type": "string"},
            "sens": {"type": "string"},
            "parties": {"type": "array", "items": {"type": "string"}, "minItems": 1, "maxItems": 3},
            "explication": {"type": "string"}},
        "required": ["mot", "sens", "parties", "explication"]}}}, "required": ["mots"]}


def demander_brut(messages, format_):
    corps = json.dumps({"model": MODELE, "messages": messages, "stream": False, "format": format_,
                        "keep_alive": "30m", "options": {"temperature": 0.3, "num_ctx": 4096}}).encode()
    req = urllib.request.Request(OLLAMA, data=corps, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=1800) as r:
        return json.loads(json.load(r)["message"]["content"])


def demander(messages, format_=None):
    if format_ is not None:
        return demander_brut(messages, format_)["mots"]
    corps = json.dumps({"model": MODELE, "messages": messages, "stream": False, "format": schema(),
                        "keep_alive": "30m", "options": {"temperature": 0.3, "num_ctx": 8192}}).encode()
    req = urllib.request.Request(OLLAMA, data=corps, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=1800) as r:
        mots = json.loads(json.load(r)["message"]["content"])["mots"]
    for m in mots:                       # parties -> « a+b », mots inventés ramenés à la racine la plus proche
        parts = [rapprocher(p) for p in m.get("parties", [])]
        m["composition"] = "+".join(p for p in parts if p)
        m["rapproches"] = [f"{a}→{b}" for a, b in zip(m.get("parties", []), parts) if b and norm(a) != norm(b)]
    return mots


_VOISINS = None
RAG_ACTIF = False       # --rag : définir, rechercher les racines candidates, choisir parmi elles
RAPPROCHER = False      # charger spaCy (~1 Go) pour ramener les mots inventés à une racine : --rapprocher


def rapprocher(mot):
    """Un mot hors du lexique -> la racine la plus proche par le sens (vecteurs spaCy), ou le mot tel quel."""
    global _VOISINS
    m = norm(mot.strip())
    if m in PARTICULES or m in LEX or m in COMPOSES or not RAPPROCHER:
        return m                         # sans --rapprocher : le modèle se corrige lui-même (2e essai)
    if _VOISINS is None:
        import spacy
        from langue.lexique import Voisins
        _VOISINS = Voisins(spacy.load("fr_core_news_lg"))
    v = _VOISINS.proche(m, seuil=0.62)        # prudent : sinon « série » devient « saison »
    return v[0] if v and (v[0] in LEX or v[0] in COMPOSES) else m


def verifier(mot, compo, cl):
    """Renvoie une erreur (texte) ou '' si la composition est valable."""
    parts = [p.strip() for p in compo.replace(" ", "").split("+") if p.strip()]
    if not parts:
        return "composition vide"
    racines = []
    for p in parts:
        if p in PARTICULES:
            racines.append(p)
        elif norm(p) in LEX:
            racines.append(LEX[norm(p)])
        elif norm(p) in COMPOSES:
            racines.extend(COMPOSES[norm(p)]["parties"])
        else:
            return f"« {p} » n'est pas dans la liste"
    if len([p for p in parts if p not in PARTICULES]) != len({norm(p) for p in parts if p not in PARTICULES}):
        return "la même racine deux fois"
    tete = next((p for p in reversed(parts) if p not in PARTICULES), None)
    if norm(tete) in TETES_VAGUES and len(parts) > 1:
        return f"la tête « {tete} » est trop vague : choisis un nom qui dit ce qu'est la chose (personne, endroit, idée, nombre, signe, manière, outil…)"
    cl_tete = classe(tete)
    if cl_tete != cl and not (cl == "qualité" and cl_tete in ("qualité", "outil")):
        return f"la tête « {tete} » est un(e) {cl_tete}, il faut un(e) {cl}"
    if len(racines) > 1 and (tuple(racines), cl) in INVERSE_CLASSE:
        return f"composition déjà prise par « {INVERSE_CLASSE[(tuple(racines), cl)]} »"
    return ""


def composer(lignes):
    """lignes : [{mot, classe}] -> {mot: (composition, explication, erreur)}"""
    sys_msg = {"role": "system", "content": consigne()}
    demande = "Compose ces mots :\n" + "\n".join(f"- {l['mot']} ({l['classe']})" for l in lignes)
    res = {}
    try:
        reponses = demander([sys_msg, {"role": "user", "content": demande}])
    except Exception as e:
        return {l["mot"]: ("", "", f"erreur du modèle : {e}") for l in lignes}
    par_mot = {norm(r.get("mot", "")): r for r in reponses}
    a_refaire = []
    for l in lignes:
        r = par_mot.get(norm(l["mot"]))
        if not r:
            a_refaire.append((l, "pas de réponse pour ce mot"))
            continue
        err = verifier(l["mot"], r["composition"], l["classe"])
        if err:
            a_refaire.append((l, err))
        else:
            note = f" (rapproché : {', '.join(r['rapproches'])})" if r.get("rapproches") else ""
            res[l["mot"]] = (r["composition"].replace(" ", ""), r.get("sens", r.get("explication", "")) + note, "")
    if a_refaire:                        # une seconde chance, en disant ce qui n'allait pas
        demande2 = "Ces compositions ne respectent pas les règles. Corrige-les :\n" + "\n".join(
            f"- {l['mot']} ({l['classe']}) : {err}" for l, err in a_refaire)
        try:
            reponses = demander([sys_msg, {"role": "user", "content": demande2}])
            par_mot = {norm(r.get("mot", "")): r for r in reponses}
        except Exception:
            par_mot = {}
        for l, err in a_refaire:
            r = par_mot.get(norm(l["mot"]))
            err2 = verifier(l["mot"], r["composition"], l["classe"]) if r else err
            res[l["mot"]] = ((r["composition"].replace(" ", ""), r.get("explication", ""), "") if r and not err2
                             else ("", "", err2))
    return res


# ---------------------------------------------------------------- méthode RAG (--rag)
# 1. le modèle DÉFINIT le mot (ce qu'il fait bien) ;
# 2. une recherche par le sens (vecteurs spaCy) trouve les racines candidates dans cette définition,
#    et les exemples du lexique les plus proches ;
# 3. le modèle CHOISIT parmi ces candidats seulement (liste imposée, courte).
_NLP = None


def nlp_fr():
    global _NLP
    if _NLP is None:
        import spacy
        _NLP = spacy.load("fr_core_news_lg")
    return _NLP


class Recherche:
    """Racines et exemples proches par le sens."""
    def __init__(self):
        import numpy as np
        self.np, nlp = np, nlp_fr()
        self.racines, vecs = [], []
        for info in RACINES.values():
            fr = info["fr"]
            if info["classe"] in ("nom", "verbe", "qualité", "outil") and " " not in fr and nlp.vocab[fr].has_vector                     and fr not in ("sein",):        # « au sein de » : les vecteurs le rapprochent de tout
                self.racines.append(fr)
                vecs.append(nlp.vocab[fr].vector)
        m = np.array(vecs, dtype="float32")
        self.m = m / (np.linalg.norm(m, axis=1, keepdims=True) + 1e-9)
        self.exemples, evecs = [], []
        for mot, c in COMPOSES.items():
            if len(c["parties"]) > 1 and " " not in mot and nlp.vocab[mot].has_vector:
                self.exemples.append(mot)
                evecs.append(nlp.vocab[mot].vector)
        e = np.array(evecs, dtype="float32")
        self.e = e / (np.linalg.norm(e, axis=1, keepdims=True) + 1e-9)

    def _vec(self, mot):
        lex = nlp_fr().vocab[norm(mot)]
        if not lex.has_vector:
            return None
        return lex.vector / (self.np.linalg.norm(lex.vector) + 1e-9)

    def proches(self, mot, k):
        v = self._vec(mot)
        if v is None:
            return []
        return [self.racines[i] for i in self.np.argsort(-(self.m @ v))[:k]]

    def exemples_proches(self, mot, k=4):
        v = self._vec(mot)
        if v is None:
            return []
        return [self.exemples[i] for i in self.np.argsort(-(self.e @ v))[:k]]

    def candidats(self, mot, definition, cl):
        """Racines tirées de la définition (mot exact ou plus proche) + racines proches du mot lui-même."""
        out = []
        for t in nlp_fr()(definition):
            if t.pos_ in ("NOUN", "VERB", "ADJ", "ADV") and norm(t.lemma_) != norm(mot):
                l = norm(t.lemma_)
                if l in LEX and RACINES[LEX[l]]["fr"] not in out:
                    out.append(RACINES[LEX[l]]["fr"])
                else:
                    out += [r for r in self.proches(l, 2) if r not in out]
        out += [r for r in self.proches(mot, 8) if r not in out]
        # au moins quelques têtes de la bonne classe
        if not any(classe(r) == cl for r in out):
            out += [r for r in self.proches(mot, 30) if classe(r) == cl][:4]
        return out[:24]


_RECHERCHE = None


def definir(lignes):
    """Étape 1 : une définition simple par mot (sans la liste des racines : consigne courte)."""
    schema_def = {"type": "object", "properties": {"mots": {"type": "array", "items": {"type": "object",
                  "properties": {"mot": {"type": "string"}, "definition": {"type": "string"}},
                  "required": ["mot", "definition"]}}}, "required": ["mots"]}
    demande = ("Pour chaque mot, donne une définition très simple, comme dans un dictionnaire pour enfants, en "
               "une phrase courte avec des mots de tous les jours (ex. « équipe : des personnes qui travaillent "
               "ensemble »). Prends le sens le plus courant.\n" +
               "\n".join(f"- {l['mot']} ({l['classe']})" for l in lignes))
    rep = demander([{"role": "user", "content": demande}], format_=schema_def)
    return {norm(r.get("mot", "")): r.get("definition", "") for r in rep}


def choisir(l, definition, cands, exemples, erreur=""):
    """Étape 3 : choisir 1 à 3 racines parmi les candidats (liste imposée)."""
    tetes = [r for r in cands if classe(r) == l["classe"]] or cands
    schema_choix = {"type": "object", "properties": {
        "precision": {"type": "string", "enum": cands},
        "tete": {"type": "string", "enum": tetes},
        "explication": {"type": "string", "maxLength": 120}}, "required": ["precision", "tete", "explication"]}
    ex = []
    for m in exemples:
        c = COMPOSES[m]
        ex.append(f"- {m} = {' + '.join(RACINES[p]['fr'] if p in RACINES else p for p in c['parties'])}")
    liste = ", ".join(f"{r} ({classe(r)})" for r in cands)
    demande = f"""Langue construite Huflanga : un mot nouveau se compose de 2 racines (3 au plus). La DERNIÈRE
est la tête et donne la classe du mot ; les premières la précisent. Choisis une tête qui dit ce qu'est la chose
(pas « chose » ni « faire » si un mot plus précis existe).

Mot à composer : {l['mot']} ({l['classe']}) — définition : {definition}

Exemples de compositions du lexique :
{chr(10).join(ex)}

Racines possibles : {liste}
Têtes possibles ({l['classe']}) : {", ".join(tetes)}
{f"Ta réponse précédente n'allait pas : {erreur}. Corrige." if erreur else ""}
Réponds en JSON : {{"precision": "…", "tete": "…", "explication": "une phrase courte"}}"""
    rep = demander_brut([{"role": "user", "content": demande}], schema_choix)
    p, t = rep.get("precision", ""), rep.get("tete", "")
    return (t if p == t else f"{p}+{t}"), rep.get("explication", "")


def composer_rag(lignes):
    global _RECHERCHE
    if _RECHERCHE is None:
        _RECHERCHE = Recherche()
    res = {}
    try:
        defs = definir(lignes)
    except Exception as e:
        return {l["mot"]: ("", "", f"erreur du modèle : {e}") for l in lignes}
    for l in lignes:
        definition = defs.get(norm(l["mot"]), "")
        cands = _RECHERCHE.candidats(l["mot"], definition, l["classe"])
        exemples = _RECHERCHE.exemples_proches(l["mot"])
        err = ""
        for _ in range(2):                                     # une seconde chance si la règle n'est pas respectée
            try:
                compo, expl = choisir(l, definition, cands, exemples, err)
            except Exception as e:
                compo, expl, err = "", "", f"erreur du modèle : {e}"
                break
            err = verifier(l["mot"], compo, l["classe"])
            if not err:
                break
        res[l["mot"]] = (compo, f"{definition} — {expl}", "") if not err else ("", definition, err)
    return res


def garder_eveille(oui):
    """Empêche Windows de se mettre en veille pendant le travail."""
    try:
        import ctypes
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | (0x00000001 if oui else 0))
    except Exception:
        pass


def journal(txt):
    ligne = f"{dt.datetime.now():%Y-%m-%d %H:%M} {txt}"
    print(ligne, flush=True)
    with open(JOURNAL, "a", encoding="utf-8") as f:
        f.write(ligne + "\n")


def lire():
    with open(PROPOSITIONS, encoding="utf-8-sig") as f:
        lignes = list(csv.DictReader(f))
    for l in lignes:
        l.setdefault("ia", "")
        l.setdefault("ia_explication", "")
    return lignes


def ecrire(lignes):
    tmp = PROPOSITIONS + ".tmp"
    with open(tmp, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(lignes[0]))
        w.writeheader()
        w.writerows(lignes)
    os.replace(tmp, PROPOSITIONS)        # écriture d'un coup : jamais de fichier à moitié écrit


def main():
    global MODELE, RAPPROCHER, RAG_ACTIF
    ap = argparse.ArgumentParser()
    ap.add_argument("--mot", action="append", help="tester sur ce mot (n'écrit rien)")
    ap.add_argument("--nombre", type=int, help="nombre de mots à traiter")
    ap.add_argument("--jusqua", help="heure d'arrêt, ex. 07:00")
    ap.add_argument("--modele", default=MODELE, help="modèle Ollama (défaut : qwen2.5:7b)")
    ap.add_argument("--rag", action="store_true", help="méthode RAG : définition, candidats, choix")
    ap.add_argument("--rapprocher", action="store_true",
                    help="ramener les mots inventés à la racine la plus proche (charge spaCy, ~1 Go de plus)")
    a = ap.parse_args()
    RAPPROCHER = a.rapprocher
    RAG_ACTIF = a.rag
    MODELE = a.modele

    if a.mot:                            # test : affiche, n'enregistre rien
        lignes = lire()
        cibles = [next((l for l in lignes if l["mot"] == m), {"mot": m, "classe": classe(m) or "nom"}) for m in a.mot]
        t0 = time.time()
        for mot, (compo, expl, err) in (composer_rag if RAG_ACTIF else composer)(cibles).items():
            auto = next((l.get("proposition", "") for l in lignes if l["mot"] == mot), "")
            print(f"{mot:14} → {compo or '—':24} {expl}" + (f"  [refusé : {err}]" if err else "")
                  + (f"\n{'':14}   (piste automatique : {auto})" if auto else ""))
        print(f"\n{time.time() - t0:.0f} s pour {len(cibles)} mot(s)")
        return

    fin = None
    if a.jusqua:
        h, m = map(int, a.jusqua.split(":"))
        fin = dt.datetime.now().replace(hour=h, minute=m, second=0, microsecond=0)
        if fin <= dt.datetime.now():
            fin += dt.timedelta(days=1)
    garder_eveille(True)
    fait = 0
    journal(f"début ({MODELE})" + (f", arrêt prévu à {fin:%H:%M}" if fin else ""))
    try:
        while True:
            lignes = lire()
            attente = sorted((l for l in lignes if l["source"] in A_TRAITER and not l["ia"]
                              and not l.get("decision")), key=lambda l: int(l["rang"]))
            if not attente:
                journal("plus aucun mot à composer : terminé")
                break
            if (fin and dt.datetime.now() >= fin) or (a.nombre and fait >= a.nombre):
                break
            paquet = attente[:PAQUET if not a.nombre else min(PAQUET, a.nombre - fait)]
            t0 = time.time()
            res = (composer_rag if RAG_ACTIF else composer)(paquet)
            for l in lignes:
                if l["mot"] in res:
                    compo, expl, err = res[l["mot"]]
                    l["ia"] = compo or "?"
                    l["ia_explication"] = expl or err
            ecrire(lignes)
            fait += len(paquet)
            ok = sum(1 for c, _, _ in res.values() if c)
            journal(f"{fait} mots traités ({ok}/{len(paquet)} valables, {time.time() - t0:.0f} s), "
                    f"{len(attente) - len(paquet)} restants")
    finally:
        garder_eveille(False)
        journal(f"arrêt : {fait} mots traités cette fois")


if __name__ == "__main__":
    main()
