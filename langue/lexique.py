"""Lexique partagé par les deux sens de traduction.

Deux sources, toutes deux dans langue/data :
  lexique.csv   les racines (générées par generer_lexique.py), une par concept
  composes.csv  les mots formés de plusieurs racines, et les simples synonymes

Un composé suit la grammaire existante : les premières racines sont des épithètes
(ou des adverbes devant un verbe) et la dernière porte la trame et l'accent, comme
« luta WIli » = frère. Les particules de valence et de phase (ǁa, ǀo…) se placent
après le verbe : « apprendre+ǁa » = faire apprendre = enseigner.
"""
import csv
import os
import re
import unicodedata

ICI = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ICI, "data")
PARTICULES = {"ǁa", "ǁe", "ǀa", "ǀe", "ǀi", "ǀo", "ǀu"}


def norm(s):
    s = unicodedata.normalize("NFC", s.lower().strip()).replace("’", "'")
    return s


def variantes(mot):
    """Graphies à essayer pour un mot (spaCy écrit parfois « oeil » pour « œil »)."""
    m = norm(mot)
    out = [m]
    for a, b in (("oe", "œ"), ("ae", "æ")):
        if a in m:
            out.append(m.replace(a, b))
    return out


def francais(concept):
    """« frère / sœur » -> « frère » ; « être (copule) » -> « être »."""
    return re.sub(r"\(.*?\)", "", concept.split(" / ")[0]).strip()


RACINES = {}   # racine -> {concept, classe, genre, fr}
LEX = {}       # mot français -> racine
with open(os.path.join(DATA, "lexique.csv"), encoding="utf-8") as f:
    _lignes = list(csv.DictReader(f))
# les concepts passent avant les corrélatifs : « personne » = être humain (lama), pas « nul » (katu)
for r in sorted(_lignes, key=lambda r: r["classe"] == "corrélatif"):
    RACINES[r["racine"]] = {"concept": r["concept"], "classe": r["classe"],
                            "genre": r.get("genre", ""), "fr": francais(r["concept"])}
    for part in re.sub(r"\(.*?\)", "", r["concept"]).split("/"):
        k = norm(part)
        if k and k not in LEX:
            LEX[k] = r["racine"]

COMPOSES = {}          # mot français -> {parties: [racines ou particules], classe, genre}
INVERSE_COMPOSES = {}  # tuple de racines (≥ 2) -> mot français (le premier listé l'emporte)
# même tuple, selon l'emploi : toute racine peut être nom ou verbe (calcul / calculer = nombre + penser)
INVERSE_CLASSE = {}    # (tuple, classe) -> mot français
ERREURS_COMPOSES = []
with open(os.path.join(DATA, "composes.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(f):
        parties = []
        for p in r["composition"].split("+"):
            p = p.strip()
            if p in PARTICULES:
                parties.append(p)
            elif norm(p) in LEX:
                parties.append(LEX[norm(p)])
            else:
                ERREURS_COMPOSES.append(f"{r['mot']} : « {p} » n'est pas dans le lexique")
                parties = None
                break
        if not parties:
            continue
        mot = norm(r["mot"])
        if mot in LEX:
            continue  # une racine du lexique a priorité sur un composé
        COMPOSES[mot] = {"parties": parties, "classe": r["classe"], "genre": r.get("genre", "")}
        INVERSE_CLASSE.setdefault((tuple(parties), r["classe"]), r["mot"])
        if len(parties) > 1:
            INVERSE_COMPOSES.setdefault(tuple(parties), r["mot"])


def chercher(lemme):
    """Mot français -> liste de parties (racines et particules), ou None.

    Une seule partie = racine simple. Essaie aussi la forme sans « se » (« se laver »).
    """
    if not lemme:
        return None
    for v in variantes(lemme):
        cands = [v]
        if v.startswith(("se ", "s'")):
            cands.append(v[3:] if v.startswith("se ") else v[2:])
        for c in cands:
            if c in LEX:
                return [LEX[c]]
            if c in COMPOSES:
                return list(COMPOSES[c]["parties"])
    return None


def classe(lemme):
    """Classe (verbe, nom, qualité, outil, corrélatif) d'un mot français connu, ou None."""
    for v in variantes(lemme):
        if v in LEX:
            return RACINES[LEX[v]]["classe"]
        if v in COMPOSES:
            return COMPOSES[v]["classe"]
    return None


def racine(lemme):
    """Racine simple d'un mot, ou None (les composés ne comptent pas)."""
    p = chercher(lemme)
    return p[0] if p and len(p) == 1 else None


# ---------------------------------------------------------------- approximation par le sens
class Voisins:
    """Trouve le mot du lexique le plus proche par le sens (vecteurs du modèle spaCy).

    Dernier recours pour un mot absent : la traduction est marquée comme approximative.
    """
    def __init__(self, nlp):
        import numpy as np
        self.np = np
        self.ok = nlp.vocab.vectors.shape[0] > 0
        self.cles, vecs = [], []
        if not self.ok:
            return
        mots = list(LEX) + list(COMPOSES)
        for m in mots:
            if " " in m or "'" in m:
                continue
            lex = nlp.vocab[m]
            if lex.has_vector:
                self.cles.append(m)
                vecs.append(lex.vector)
        self.mat = np.array(vecs, dtype="float32")
        self.mat /= np.linalg.norm(self.mat, axis=1, keepdims=True) + 1e-9
        self.nlp = nlp

    def proche(self, mot, seuil=0.45):
        if not self.ok or not self.cles or not mot.replace("-", "").isalpha():
            return None
        lex = self.nlp.vocab[norm(mot)]
        if not lex.has_vector:
            return None
        v = lex.vector / (self.np.linalg.norm(lex.vector) + 1e-9)
        sims = self.mat @ v
        i = int(sims.argmax())
        if sims[i] < seuil or self.cles[i] == norm(mot):
            return None
        return self.cles[i], float(sims[i])


# ---------------------------------------------------------------- noms propres
# Un nom propre se prononce dans sa langue et s'écrit en API (spécification, « Noms propres »).
# Le traducteur ne connaît pas la langue d'origine : il applique les règles de lecture du français,
# ce qui convient aux noms français et donne une approximation pour les autres.
NOMS_PROPRES = {}      # API -> graphie d'origine (mémoire de la session, pour la relecture)
NOMS_DE_CATEGORIE = {
    "français": "ŋepa", "anglais": "ŋepa", "espagnol": "ŋepa", "allemand": "ŋepa",
    "italien": "ŋepa", "chinois": "ŋepa", "japonais": "ŋepa",
    "euro": "mejo", "dollar": "mejo", "yen": "mejo", "yuan": "mejo",
    "mètre": "lajo", "kilomètre": "lajo", "centimètre": "lajo", "millimètre": "lajo",
    "gramme": "lajo", "kilogramme": "lajo", "litre": "lajo", "millilitre": "lajo",
}

_VOY_FR = "aeiouyéèêëàâîïôöûùü"
_NASALES = [("ain", "ɛ̃"), ("aim", "ɛ̃"), ("ein", "ɛ̃"), ("oin", "wɛ̃"), ("ien", "jɛ̃"), ("ean", "ɑ̃"),
            ("an", "ɑ̃"), ("am", "ɑ̃"), ("en", "ɑ̃"), ("em", "ɑ̃"), ("in", "ɛ̃"), ("im", "ɛ̃"), ("yn", "ɛ̃"),
            ("ym", "ɛ̃"), ("on", "ɔ̃"), ("om", "ɔ̃"), ("un", "œ̃"), ("um", "œ̃")]
_GRAPHES = [("guill", "ɡij"), ("eaux", "o"), ("eau", "o"), ("eille", "ɛj"), ("aille", "aj"), ("ouille", "uj"), ("ille", "ij"),
            ("ieu", "jø"), ("œu", "ø"), ("eu", "ø"), ("au", "o"), ("ou", "u"), ("oi", "wa"), ("ai", "ɛ"),
            ("ei", "ɛ"), ("ch", "ʃ"), ("ph", "f"), ("th", "t"), ("gn", "ɲ"), ("qu", "k"), ("gue", "ɡə"),
            ("gui", "ɡi"), ("ç", "s"), ("é", "e"), ("è", "ɛ"), ("ê", "ɛ"), ("ë", "ɛ"), ("à", "a"), ("â", "a"),
            ("î", "i"), ("ï", "i"), ("ô", "o"), ("ö", "o"), ("û", "y"), ("ù", "y"), ("ü", "y"), ("x", "ks"),
            ("w", "w"), ("k", "k"), ("j", "ʒ"), ("r", "ʁ"), ("u", "y"), ("h", "")]


def _api_mot(m):
    m = m.lower()
    if not m:
        return ""
    er_final = len(m) > 3 and m.endswith(("er", "ez")) and m[-3] not in _VOY_FR
    # lettres finales muettes : Paris, Thomas, Arnaud, Robert
    while len(m) > 2 and m[-1] in "stdxzp" and not m.endswith(("ès", "is" if len(m) <= 3 else "#")):
        m = m[:-1]
    if er_final and m.endswith("er"):
        m = m[:-2] + "é"
    out, i = [], 0

    def suiv(k):
        return m[i + k] if i + k < len(m) else "#"

    while i < len(m):
        reste = m[i:]
        c = m[i]
        if c == suiv(1) and c not in _VOY_FR:
            i += 1                                      # consonne double : Pierre, Emma
            continue
        fait = False
        for g, p in _NASALES:      # nasale : pas devant une voyelle ni devant n/m
            if reste.startswith(g) and (len(reste) == len(g) or reste[len(g)] not in _VOY_FR + "nm"):
                out.append(p)
                i += len(g)
                fait = True
                break
        if fait:
            continue
        for g, p in _GRAPHES:
            if reste.startswith(g):
                if g == "ille" and not out:
                    continue
                out.append(p)
                i += len(g)
                fait = True
                break
        if fait:
            continue
        prec = m[i - 1] if i else "#"
        if c == "c":
            out.append("s" if suiv(1) in "eiyéèê" else "k")
        elif c == "g":
            out.append("ʒ" if suiv(1) in "eiyéèê" else "ɡ")
        elif c == "s":
            out.append("z" if prec in _VOY_FR and suiv(1) in _VOY_FR else "s")
        elif c in "iy":
            # i devant voyelle = j, sauf devant le e muet final (Marie, Sophie)
            muet = suiv(1) == "e" and suiv(2) == "#"
            out.append("j" if suiv(1) in _VOY_FR and not muet else "i")
        elif c == "e":
            if suiv(1) == "#" and i > 0:
                pass                                    # e final muet
            elif suiv(1) not in _VOY_FR and (suiv(2) not in _VOY_FR or suiv(1) == "l" and suiv(2) == "#"):
                out.append("ɛ")                         # e devant deux consonnes ou consonne finale
            else:
                out.append("ə")
        else:
            out.append(c)
        i += 1
    return "".join(out)


def api(nom):
    """Graphie française d'un nom propre -> API approximatif (« Mathieu » -> « matjø »)."""
    mots = re.split(r"[\s\-]+", nom.strip())
    res = " ".join(_api_mot(w) for w in mots if w)
    NOMS_PROPRES.setdefault(res, nom)
    return res


_RELECTURE = [("ɛ̃", "in"), ("ɑ̃", "an"), ("ɔ̃", "on"), ("œ̃", "un"), ("ʁ", "r"), ("ʒ", "j"), ("ʃ", "ch"),
              ("ɲ", "gn"), ("ø", "eu"), ("œ", "eu"), ("ə", "e"), ("ɛ", "è"), ("ɔ", "o"), ("ɡ", "g"), ("u", "ou"),
              ("y", "u"), ("ʊ", "ou"), ("ʈʂ", "tch"), ("ʂ", "ch"), ("ɪ", "i")]


def nom_lisible(ipa):
    """Nom propre en API -> graphie : celle d'origine si on la connaît, sinon une lecture à la française."""
    if ipa in NOMS_PROPRES:
        return NOMS_PROPRES[ipa]
    t = unicodedata.normalize("NFD", ipa)
    t = unicodedata.normalize("NFC", re.sub(r"[\u0300-\u0302\u030c]", "", t))   # tons (ǒ, â…)
    table = dict(_RELECTURE)
    t = re.sub("|".join(re.escape(a) for a, _ in _RELECTURE), lambda x: table[x.group(0)], t)
    return " ".join(w[:1].upper() + w[1:] for w in t.split())
