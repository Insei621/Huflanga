"""Les étapes de la composition automatique, réutilisées par outils/banc.py (mesure) et outils/nuit.py (nuit).

  1. définition   : le Wiktionnaire (langue/dictionnaire.py), à défaut le LLM
  2. candidats    : racines de la définition, des synonymes et hyperonymes, + briques fréquentes du lexique
  3. options      : toutes les paires précision + tête, préclassées par bge-m3
  4. lectures     : le LLM (7B) dit chaque option en phrases naturelles (« une aide au travail »)
  5. reranker     : bge-m3 compare ces phrases à la définition ; consensus ; coût d'une racine en plus
"""
import json
import time
import os
import sys
import urllib.error
import urllib.request

import numpy as np

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from langue.lexique import COMPOSES, RACINES, LEX, norm, classe  # noqa: E402

OLLAMA = "http://localhost:11434/api/chat"
EMBED = "http://localhost:11434/api/embed"
MODELE_EMBED = "bge-m3"
TETES_VAGUES = {"chose", "faire"}
_NLP = None
_EMB = {}


def nlp_fr():
    global _NLP
    if _NLP is None:
        import spacy
        _NLP = spacy.load("fr_core_news_lg")
    return _NLP


# ---------------------------------------------------------------- appels aux modèles
def llm(demande, schema, modele, temperature=0.2):
    corps = json.dumps({"model": modele, "messages": [{"role": "user", "content": demande}], "stream": False,
                        "format": schema, "keep_alive": "30m",
                        "options": {"temperature": temperature, "num_ctx": 4096}}).encode()
    req = urllib.request.Request(OLLAMA, data=corps, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=1800) as r:
        return json.loads(json.load(r)["message"]["content"])


def emb(textes):
    """Embeddings bge-m3 normalisés, gardés en mémoire."""
    textes = [t.strip() or "?" for t in textes]          # un texte vide est refusé par Ollama
    manque = [t for t in dict.fromkeys(textes) if t not in _EMB]
    for i in range(0, len(manque), 128):
        corps = json.dumps({"model": MODELE_EMBED, "input": manque[i:i + 128], "keep_alive": "30m"}).encode()
        req = urllib.request.Request(EMBED, data=corps, headers={"Content-Type": "application/json"})
        for essai in range(4):                       # le processus de bge-m3 peut tomber : Ollama le relance
            try:
                r = urllib.request.urlopen(req, timeout=600)
                break
            except urllib.error.HTTPError as err:
                if essai == 3:
                    raise RuntimeError(f"bge-m3 refuse : {err.read()[:200]!r}") from None
                time.sleep(3 + 5 * essai)
        with r:
            for t, e in zip(manque[i:i + 128], json.load(r)["embeddings"]):
                v = np.array(e, dtype="float32")
                _EMB[t] = v / (np.linalg.norm(v) + 1e-9)
    return np.array([_EMB[t] for t in textes])


def decharger(modele, embed=False):
    url, corps = (EMBED, {"model": modele, "input": "", "keep_alive": 0}) if embed else \
        (OLLAMA, {"model": modele, "messages": [], "keep_alive": 0})
    try:
        urllib.request.urlopen(urllib.request.Request(url, data=json.dumps(corps).encode(),
                               headers={"Content-Type": "application/json"}), timeout=60).read()
    except Exception:
        pass


# ---------------------------------------------------------------- 0. dérivation grammaticale
AGENT = ("-eur", "-euse", "-ier", "-ière", "-iste", "-ien", "-ienne", "-ant")


def connu(mot):
    """La racine (forme française) d'un mot du lexique : racine elle-même, ou composé existant."""
    l = norm(mot)
    if l in LEX:
        return RACINES[LEX[l]]["fr"]
    if l in COMPOSES:                       # un alias d'une seule racine (travail → travailler) : sa racine
        p = COMPOSES[l]["parties"]
        return RACINES[p[0]]["fr"] if len(p) == 1 and p[0] in RACINES else l
    return None


def derivation(mot, cl, exclure=None):
    """Étape 0 : le mot se forme-t-il par la grammaire à partir d'un mot qu'on a déjà ?
    Toute racine peut être nom ou verbe (blanchir = blanc employé comme verbe, + ǀa « se mettre à ») ;
    l'agent en -eur se compose avec « personne » (chasseur = chasser + personne) ; un mot composé en
    français reprend ses deux parties (longtemps = long + temps). Renvoie (proposition, explication) ou None."""
    from langue import dictionnaire as dico
    ety = dico.etymologie(mot, cl)
    if ety:
        bases = [b for b in (connu(x) for x in ety["bases"]) if b and b != exclure and norm(b) != norm(mot)]
        bases = list(dict.fromkeys(bases))
        if ety["type"] == "composé" and len(bases) >= 2:
            tete = next((b for b in reversed(bases) if classe(b) == cl), bases[-1])
            prec = next(b for b in bases if b != tete)
            return f"{prec}+{tete}", f"composé en français : {prec} + {tete}"
        if bases:
            b = bases[0]
            if ety["suffixe"] in AGENT and cl == "nom" and classe(b) == "verbe":
                return f"{b}+personne", f"agent (« {ety['suffixe']} ») : celui qui {b}"
            if classe(b) != cl or cl == "verbe":
                return b, f"dérivé de « {b} » : la racine employée comme {cl}" + \
                    (" (ǀa = se mettre à, devenir)" if cl == "verbe" and classe(b) == "qualité" else "")
    for b in (connu(x) for x in dico.apparentes(mot)):          # pleuvoir → pluie, sucré → sucre
        n = 2 if len(norm(mot)) <= 8 else 3                      # pleuvoir/pluie ; président ≠ principal
        if b and b != exclure and norm(b)[:n] == norm(mot)[:n] and norm(b) != norm(mot) and classe(b) != cl:
            if cl == "nom" and classe(b) == "verbe" and norm(mot).endswith(tuple(s[1:] for s in AGENT)):
                return f"{b}+personne", f"agent : celui qui {b}"
            return b, f"apparenté à « {b} » : la racine employée comme {cl}"
    return None


# ---------------------------------------------------------------- 1. définition
def choisir_sens(guide, sens):
    """Le sens du dictionnaire le plus proche du sens courant donné par le LLM (guide)."""
    if not sens:
        return guide
    if not guide:
        return sens[0]
    E = emb([guide] + sens)
    return sens[int(np.argmax(E[1:] @ E[0]))]


# ---------------------------------------------------------------- 2. candidats
def roles(exclure=None):
    """Combien de fois chaque racine est tête ou précision dans les compositions validées
    (exclure : un mot dont on retire la composition du comptage, pour le banc d'essai)."""
    tete, prec = {}, {}
    for m, c in COMPOSES.items():
        if m == exclure:
            continue
        fr = [RACINES[p]["fr"] for p in c["parties"] if p in RACINES]
        if len(fr) < 2:
            continue
        tete[fr[-1]] = tete.get(fr[-1], 0) + 1
        for r in fr[:-1]:
            prec[r] = prec.get(r, 0) + 1
    return tete, prec


def briques(cl, tete, prec, n_tete=15, n_prec=25):
    tt = [r for r, _ in sorted(tete.items(), key=lambda x: -x[1]) if classe(r) == cl][:n_tete]
    pp = [r for r, _ in sorted(prec.items(), key=lambda x: -x[1])][:n_prec]
    return list(dict.fromkeys(tt + pp))


class Vecteurs:
    """Racines proches par le sens (vecteurs de mots spaCy)."""
    def __init__(self):
        nlp = nlp_fr()
        self.racines, vecs = [], []
        for info in RACINES.values():
            fr = info["fr"]
            if info["classe"] in ("nom", "verbe", "qualité", "outil") and " " not in fr and fr != "sein" \
                    and nlp.vocab[fr].has_vector:
                self.racines.append(fr)
                vecs.append(nlp.vocab[fr].vector)
        m = np.array(vecs, dtype="float32")
        self.m = m / (np.linalg.norm(m, axis=1, keepdims=True) + 1e-9)

    def proches(self, mot, k):
        lex = nlp_fr().vocab[norm(mot)]
        if not lex.has_vector or k <= 0:
            return []
        v = lex.vector / (np.linalg.norm(lex.vector) + 1e-9)
        return [self.racines[i] for i in np.argsort(-(self.m @ v))[:k]]


def racine_de(mot, vec, k_proches=2, exclure=None):
    """Le mot lui-même s'il est racine (ou composé du lexique), sinon ses racines les plus proches."""
    l = norm(mot)
    if l == exclure:
        return []
    if l in LEX:
        return [RACINES[LEX[l]]["fr"]]
    if l in COMPOSES:
        return [connu(l)]
    return vec.proches(l, k_proches)


def candidats(mot, cl, definition, vec, liens=(), tete=None, prec=None, k_mot=8, avec_briques=True):
    """liens : synonymes et hyperonymes du dictionnaire (ils donnent souvent la tête)."""
    out = []
    for lien in liens:                                    # d'abord les hyperonymes / synonymes
        out += [r for r in racine_de(lien, vec, 1, exclure=norm(mot)) if r not in out]
    for t in nlp_fr()(definition):
        if t.pos_ in ("NOUN", "VERB", "ADJ", "ADV") and norm(t.lemma_) != norm(mot):
            out += [r for r in racine_de(t.lemma_, vec, 2, exclure=norm(mot)) if r not in out]
    out += [r for r in vec.proches(mot, k_mot) if r not in out and r != norm(mot)]
    if avec_briques and tete is not None:
        out += [r for r in briques(cl, tete, prec) if r not in out]
    return [r for r in out if r != norm(mot)]


# ---------------------------------------------------------------- 3. options
def options_paires(cands, cl):
    tetes = [r for r in cands if classe(r) == cl and r not in COMPOSES and norm(r) not in TETES_VAGUES]
    opts = list(tetes)
    for t in tetes:
        opts += [f"{p}+{t}" for p in cands if p != t and norm(p) not in TETES_VAGUES]
    return opts


def lecture_brute(compo):
    parts = compo.split("+")
    return parts[-1] + (" — " + " ".join(parts[:-1]) if len(parts) > 1 else "")


def cites(definition, liens=()):
    doc = nlp_fr()(definition)
    return {norm(t.lemma_) for t in doc} | {norm(t.text) for t in doc} | {norm(l) for l in liens}


PREFILTRE = 60


def prefiltrer(definition, opts, n):
    """Préfiltre instantané : chaque racine encodée une fois ; une paire ≈ tête + 0,7 × précision."""
    racines = sorted({r for o in opts for r in o.split("+")})
    E = emb([definition] + racines)
    d, V = E[0], dict(zip(racines, E[1:]))
    sc = []
    for o in opts:
        rs = o.split("+")
        v = V[rs[-1]] + 0.7 * sum(V[r] for r in rs[:-1])
        sc.append((float(v @ d) / (np.linalg.norm(v) + 1e-9) - 0.03 * (len(rs) - 1), o))
    return [o for _, o in sorted(sc, reverse=True)[:n]]


def noter(definition, opts, textes=None, K=0.05, cout=0.06, R=0.0, tete=None, prec=None, liens=()):
    """textes : {option: [phrases]} (étape 4) ; sinon la lecture brute « tête — précision »."""
    vues = cites(definition, liens)
    if len(opts) > PREFILTRE:
        opts = prefiltrer(definition, opts, PREFILTRE)
    lect = {o: (textes.get(o) if textes and textes.get(o) else [lecture_brute(o)]) for o in opts}
    tous = [t for o in opts for t in lect[o]]
    E = emb([definition] + tous)
    sims = dict(zip(tous, E[1:] @ E[0]))
    out = []
    for o in opts:
        rs = o.split("+")
        s = max(float(sims[t]) for t in lect[o])
        s += K * sum(1 for r in rs if norm(r) in vues) / len(rs)
        if R and tete is not None:
            s += R * (np.log1p(tete.get(rs[-1], 0)) + sum(np.log1p(prec.get(r, 0)) for r in rs[:-1])) / len(rs)
        out.append((s - cout * (len(rs) - 1), o))
    return sorted(out, reverse=True)


# ---------------------------------------------------------------- 4. lectures en phrases (LLM)
PARALLELE = 4      # requêtes simultanées (OLLAMA_NUM_PARALLEL) : une lecture des poids sert plusieurs réponses

# Consigne FIXE, toujours identique et en tête : Ollama garde en mémoire un début de consigne déjà lu
# (cache de préfixe), il ne relit alors que la liste.
CONSIGNE_LECT = """Chaque ligne est un mot composé : la DERNIÈRE idée est la tête (ce qu'est la chose), celles
d'avant la précisent. Dis chaque mot en 1 à 3 petites phrases françaises naturelles, les lectures les plus
plausibles, en commençant par la tête. Une ligne d'un seul mot : dis ce mot simplement.
Exemples :
- travail + aide → « une aide au travail », « une aide pour travailler »
- aide + travail → « un travail qui aide », « un travail d'aide »
- travailler + manière → « une manière de travailler »
- endroit → « un endroit, un lieu »
Réponds en JSON : {"reponses": [{"composition": "a + b", "lectures": ["…", "…"]}]}

Mots :
"""


def lectures(options, modele, par_appel=12, parallele=None):
    """Le LLM dit chaque composition en 1 à 3 petites phrases françaises naturelles. Il ne sait pas
    quel mot est cherché : ses phrases ne trichent pas. Les lots partent en parallèle."""
    from concurrent.futures import ThreadPoolExecutor
    schema = {"type": "object", "properties": {"reponses": {"type": "array", "items": {"type": "object",
              "properties": {"composition": {"type": "string"},
                             "lectures": {"type": "array", "items": {"type": "string", "maxLength": 60},
                                          "minItems": 1, "maxItems": 3}},
              "required": ["composition", "lectures"]}}}, "required": ["reponses"]}

    def un_lot(lot):
        demande = CONSIGNE_LECT + "\n".join(f"- {o.replace('+', ' + ')}" for o in lot)
        try:
            rep = llm(demande, schema, modele)
        except Exception:
            return {}
        out = {}
        for r in rep.get("reponses", []):
            cle = r.get("composition", "").replace(" ", "")
            if cle in lot:
                out[cle] = [x for x in r.get("lectures", []) if x.strip()]
        return out

    from concurrent.futures import as_completed
    import time as _t
    lots = [options[i:i + par_appel] for i in range(0, len(options), par_appel)]
    out, t0 = {}, _t.time()
    with ThreadPoolExecutor(max_workers=parallele or PARALLELE) as ex:
        futurs = [ex.submit(un_lot, lot) for lot in lots]
        for k, f in enumerate(as_completed(futurs), 1):
            res = f.result()
            out.update(res)
            if VERBEUX:
                print(f"      lot {k}/{len(lots)} fini à {_t.time() - t0:5.1f} s ({len(res)} options lues)", flush=True)
    return out


VERBEUX = False
