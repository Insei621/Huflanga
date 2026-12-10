"""Traducteur langue construite -> français (v0.1), hors ligne, sans spaCy.

  python -m langue.traducteur "ripa-ka wili-wa ve tiju-la kakin-ka"     (le sens est détecté)
  python -m langue.traducteur --inverse "..."                            (force ce sens)

Trois étapes, toutes déduites des grilles de la spécification :
  1. chaque mot est découpé en syllabes et décodé (racine, trames, rôle, nombre…) ;
  2. la phrase est analysée : propositions (le verbe ferme toujours la proposition, SOV),
     propositions enchâssées ouvertes par ʘ, groupes nominaux (possesseur, épithètes, nombre, nom) ;
  3. le français est produit : ordre SVO, articles, accords, conjugaison (conjugaison.py).

La traduction donne aussi une glose mot à mot, utile quand le français produit est maladroit.
"""
import re

try:
    from langue import conjugaison as cj
    from langue.lexique import RACINES, COMPOSES, INVERSE_COMPOSES, INVERSE_CLASSE, PARTICULES, LEX, nom_lisible, api, NOMS_DE_CATEGORIE, chercher
except ImportError:
    import conjugaison as cj
    from lexique import RACINES, COMPOSES, INVERSE_COMPOSES, INVERSE_CLASSE, PARTICULES, LEX, nom_lisible, api, NOMS_DE_CATEGORIE, chercher

VOY = "aeiou"
DIG = ["da", "ve", "di", "vo", "du", "va", "de", "vi", "do", "vu"]
DIGV = {d: i for i, d in enumerate(DIG)}
POW = {"ga": 10, "ge": 100, "gi": 1000, "go": 10**6, "gu": 10**9}
NEG = {"ʔa": "pas", "ʔe": "pas encore", "ʔi": "pas du tout", "ʔo": "plus", "ʔu": "jamais"}
PHASE = {"ǀa": ("se mettre", "à"), "ǀe": ("continuer", "à"), "ǀi": ("finir", "de"), "ǀo": ("arrêter", "de"),
         "ǀu": ("recommencer", "à")}
PART = {"ha": "question", "he": "ordre", "hi": "exclamation", "ho": "topique"}
CATS = {"lama": "personne", "nuka": "pays", "lomu": "ville", "kowe": "village", "kime": "rivière", "kisu": "montagne",
        "jimi": "animal", "pali": "chose", "ŋepa": "langue", "mejo": "monnaie", "lajo": "unité de mesure"}
NOMS_PAR_API = {(cat, api(nom)): nom for nom, cat in NOMS_DE_CATEGORIE.items()}
ROLE_GLOSE = {"w": "sujet", "l": "objet", "j": "avec", "p": "dans", "f": "vers dans", "m": "hors de",
              "t": "sur/à", "s": "vers/à", "n": "depuis/que", "k": "chez/de", "x": "vers chez", "ŋ": "de chez"}
NOMBRE_GLOSE = {"a": "sg", "e": "duel", "i": "pl", "o": "massif", "u": "générique"}
C_CONS = set("ptkfsxmnŋ")
A_CONS = {"p": ("passé", ""), "t": ("présent", ""), "k": ("futur", ""), "f": ("passé", "avant"),
          "s": ("présent", "avant"), "x": ("futur", "avant"), "m": ("passé", "après"), "n": ("présent", "après"),
          "ŋ": ("futur", "après")}
ASP = {"a": "neutre", "i": "perfectif", "e": "en cours", "o": "accompli", "u": "habituel"}
B_CONS = {"w": "constaté", "l": "ouï-dire", "j": "déduit"}
MODE = {"a": "réel", "e": "hypothétique", "i": "souhaité", "o": "possible", "u": "obligatoire"}
# personne de la trame C -> (personne 0-5 pour la conjugaison, pronom sujet, genre, glose)
PERS = {"pa": (0, "je", "m"), "pe": (3, "nous", "m"), "pi": (3, "nous", "m"), "po": (3, "nous", "m"),
        "ta": (1, "tu", "m"), "te": (4, "vous", "m"), "ti": (4, "vous", "m"), "sa": (4, "vous", "m"),
        "si": (4, "vous", "m"), "na": (1, "tu", "m"), "ne": (4, "vous", "m"), "ni": (4, "vous", "m"), "ke": (5, "ils", "m"), "ki": (5, "ils", "m"), "xi": (5, "elles", "f"),
        "ŋi": (5, "elles", "f"), "ŋa": (2, "ça", "m"), "ku": (2, "on", "m"), "xa": (2, "elle", "f"),
        "ka": (2, "il", "m"), None: (2, "il", "m")}
# pronoms : base -> (personne 0-5, genre, sujet, tonique, objet, datif, possessif m/f/pl)
PRONOMS = {
    "ripa": (0, "m", "je", "moi", "me", "me", ("mon", "ma", "mes")),
    "ripe": (3, "m", "nous", "nous deux", "nous", "nous", ("notre", "notre", "nos")),
    "ripi": (3, "m", "nous", "nous", "nous", "nous", ("notre", "notre", "nos")),
    "ripo": (3, "m", "nous", "nous", "nous", "nous", ("notre", "notre", "nos")),
    "ruta": (1, "m", "tu", "toi", "te", "te", ("ton", "ta", "tes")),
    "rute": (4, "m", "vous", "vous deux", "vous", "vous", ("votre", "votre", "vos")),
    "ruti": (4, "m", "vous", "vous", "vous", "vous", ("votre", "votre", "vos")),
    "rusa": (4, "m", "vous", "vous", "vous", "vous", ("votre", "votre", "vos")),
    "runa": (1, "m", "tu", "toi", "te", "te", ("ton", "ta", "tes")),
    "rune": (4, "m", "vous", "vous deux", "vous", "vous", ("votre", "votre", "vos")),
    "runi": (4, "m", "vous", "vous", "vous", "vous", ("votre", "votre", "vos")),
    "raka": (2, "m", "il", "lui", "le", "lui", ("son", "sa", "ses")),
    "rexa": (2, "f", "elle", "elle", "la", "lui", ("son", "sa", "ses")),
    "roŋa": (2, "m", "ça", "ça", "le", "lui", ("son", "sa", "ses")),
    "rake": (5, "m", "ils", "eux deux", "les", "leur", ("leur", "leur", "leurs")),
    "rexe": (5, "f", "elles", "elles deux", "les", "leur", ("leur", "leur", "leurs")),
    "roŋe": (5, "f", "elles", "elles deux", "les", "leur", ("leur", "leur", "leurs")),
    "raki": (5, "m", "ils", "eux", "les", "leur", ("leur", "leur", "leurs")),
    "rexi": (5, "f", "elles", "elles", "les", "leur", ("leur", "leur", "leurs")),
    "roŋi": (5, "f", "elles", "elles", "les", "leur", ("leur", "leur", "leurs")),
    "raku": (2, "m", "on", "on", "se", "se", ("son", "sa", "ses")),
}
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre",
        "novembre", "décembre"]
EN_LETTRES = {str(i): w for i, w in enumerate(
    "zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize".split())}
EN_LETTRES.update({"20": "vingt", "30": "trente", "100": "cent", "1000": "mille"})
SANS_ARTICLE_AVOIR = {"faim", "soif", "peur", "raison", "froid", "chaud", "mal", "besoin", "sommeil", "tort"}
LIEUX_A = {"marché", "école", "maison", "ville", "village", "champ", "mer", "montagne", "campagne", "fête",
           "travail", "hôpital", "église", "magasin", "restaurant", "bureau", "université", "bibliothèque"}
# verbes suivis d'un infinitif quand le sujet est le même (« je veux partir », pas « que je parte »)
VERBES_INF = {"vouloir": "", "aimer": "", "espérer": "", "savoir": "", "pouvoir": "", "devoir": "",
              "préférer": "", "détester": "", "essayer": "de", "oublier": "de", "décider": "de", "refuser": "de",
              "accepter": "de", "promettre": "de", "commencer": "à", "finir": "de", "apprendre": "à",
              "craindre": "de", "choisir": "de", "réussir": "à", "sembler": "", "croire": ""}
METEO = {"chaud", "froid", "beau", "doux", "frais", "humide", "sombre", "clair"}
PARTIES_CORPS = {"main", "œil", "pied", "oreille", "jambe", "bras", "genou", "dent", "tête", "visage", "cheveu",
                 "doigt", "dos", "cou", "nez", "bouche", "corps", "ongle"}
VERBES_CORPS = {"laver", "brosser", "sécher", "essuyer", "frotter", "couper", "peigner", "gratter", "casser",
                "blesser"}
PAIRES_PL = {"mains", "yeux", "pieds", "oreilles", "jambes", "bras", "genoux", "seins", "ailes", "épaules"}
# moments qui se disent seuls : jamais « sur maintenant », jamais un verbe
TEMPS_NUS = {"demain", "hier", "aujourd'hui", "maintenant", "alors", "toujours", "jamais", "un jour"}
# adverbes de temps composés (près + temps…) : leur tête avec -ta n'est pas un verbe non plus
TEMPS_COMPOSES = {tuple(COMPOSES[m]["parties"]) for m in ("bientôt", "longtemps", "autrefois") if m in COMPOSES}
NOMS_TEMPS = {"jour", "nuit", "matin", "soir", "heure", "semaine", "mois", "année", "saison", "été", "hiver",
              "temps"}
MOUVEMENT = {"aller", "venir", "arriver", "entrer", "sortir", "partir", "courir", "marcher", "voler", "nager",
             "tomber", "mettre", "jeter", "pousser", "tirer", "donner", "retourner", "monter", "descendre",
             "envoyer", "porter", "voyager", "conduire"}
DATIF = {"dire", "donner", "parler", "écrire", "montrer", "demander", "répondre", "envoyer", "apprendre",
         "promettre", "vendre", "permettre", "remercier", "acheter", "payer"}
ADJ_AVANT = {"grand", "petit", "bon", "mauvais", "beau", "jeune", "vieux", "nouveau", "long", "autre", "même",
             "premier", "dernier", "joli", "gros", "court", "haut"}
ADJ_FEM = {"beau": "belle", "vieux": "vieille", "nouveau": "nouvelle", "blanc": "blanche", "long": "longue",
           "bon": "bonne", "gros": "grosse", "sec": "sèche", "épais": "épaisse", "doux": "douce", "faux": "fausse",
           "frais": "fraîche", "gentil": "gentille", "fou": "folle", "mou": "molle", "roux": "rousse",
           "public": "publique", "favori": "favorite", "malin": "maligne", "bas": "basse"}
ADVERBES = {"bon": "bien", "mauvais": "mal", "rapide": "vite", "beaucoup": "beaucoup", "peu": "peu",
            "vrai": "vraiment", "même": "même", "autre": "autrement", "près": "près", "loin": "loin",
            "tôt": "tôt", "tard": "tard", "ensemble": "ensemble", "seul": "seul", "haut": "haut", "bas": "bas",
            "grand": "grandement", "petit": "un peu", "long": "longtemps", "fort": "fort", "doux": "doucement",
            "lent": "lentement", "premier": "d'abord", "dernier": "en dernier", "clair": "clairement"}
PLURIEL_IRREG = {"œil": "yeux", "ciel": "cieux", "travail": "travaux", "pou": "poux", "genou": "genoux",
                 "caillou": "cailloux", "bijou": "bijoux", "chou": "choux", "hibou": "hiboux", "pneu": "pneus",
                 "bleu": "bleus", "festival": "festivals", "bal": "bals", "monsieur": "messieurs"}
VOYELLE_INIT = re.compile(r"^[aeiouyéèêëàâîïôöûüœh]", re.I)
# noms de lieu employés comme prépositions : « mami-ka fomi-ta » = devant la maison
LIEUX_REL = {"devant": ("devant", "devant"), "derrière": ("derrière", "derrière"), "dessous": ("sous", "dessous"),
             "dessus": ("au-dessus de", "dessus"), "dehors": ("hors de", "dehors"),
             "autour": ("autour de", "autour"), "côté": ("à côté de", "à côté"), "milieu": ("au milieu de", "au milieu"),
             "bord": ("au bord de", "au bord")}
H_ASPIRE = {"haut", "haine", "hibou", "héros", "honte", "hache", "hasard", "hutte"}
VERBE_DE_NOM = {}      # racine de nom employée comme verbe -> verbe français (wuti -> pleuvoir)
for _mot, _c in COMPOSES.items():
    if _c["classe"] == "verbe" and len(_c["parties"]) == 1:
        _r = _c["parties"][0]
        if RACINES.get(_r, {}).get("classe") in ("nom", "qualité") and _r not in VERBE_DE_NOM:
            VERBE_DE_NOM[_r] = _mot
VERBE_DE_NOM.pop(LEX.get("fatigué"), None)   # « il est fatigué », pas « il fatigue »


# ================================================================ 1. les mots
def syllabes(w):
    """'kakinpi' -> ['ka', 'kin', 'pi'] ; le n final d'une racine (CVn) reste attaché."""
    s, i = [], 0
    while i < len(w):
        c = w[i]
        nxt = w[i + 1] if i + 1 < len(w) else ""
        if c in VOY:
            s.append(c)
            i += 1
        elif nxt and nxt in VOY:
            syl = c + nxt
            i += 2
            if i < len(w) and w[i] == "n" and not (i + 1 < len(w) and w[i + 1] in VOY):
                syl += "n"
                i += 1
            s.append(syl)
        else:
            s.append(c)
            i += 1
    return s


def _texte_nombre(v):
    """Valeur (int, float ou Fraction) -> texte français : 427, 0,03, -0,3."""
    if isinstance(v, float):
        t = f"{v:.10f}".rstrip("0").rstrip(".")
        return t.replace(".", ",")
    return str(v)


def valeur_nombre(sy):
    """Syllabes voisées -> nombre (texte), ou None.

    Chiffres (da ve di…), puissances (ga 10, ge 100, gi 10³, go 10⁶, gu 10⁹), et :
      be en tête      = moins            be vo = -3
      be + puissance  = puissance inverse vo be ga = 0,3 ; du-ge di-ga vi be gi = 0,427
      bo              = « sur »           ve bo di = 1/2
      bi              = virgule           vo bi ve du = 3,14
      ba / bu         = × 10 puissance ±  vo ba de = 3 000 000
    """
    if not sy or not all(x in DIGV or x in POW or x in ("ba", "bu", "bi", "be", "bo") for x in sy):
        return None
    if "bo" in sy:                          # fraction : chaque côté est un nombre
        i = sy.index("bo")
        haut, bas = valeur_nombre(sy[:i]), valeur_nombre(sy[i + 1:])
        if not haut or not bas or haut.startswith("?") or bas.startswith("?"):
            return "?" + "-".join(sy)
        return f"{haut}/{bas}"
    neg = sy[0] == "be" and len(sy) > 1 and sy[1] in DIGV
    s = sy[1:] if neg else list(sy)
    # « be » ailleurs n'est permis que devant une puissance (puissance inverse)
    if any(x == "be" and (k + 1 >= len(s) or s[k + 1] not in POW) for k, x in enumerate(s)) or s.count("bi") > 1:
        return "?" + "-".join(sy)
    dec = []
    if "bi" in s:
        i = s.index("bi")
        s, dec = s[:i], s[i + 1:]
    exp = next((i for i, x in enumerate(s) if x in ("ba", "bu")), None)
    if exp is not None:
        mant = "".join(str(DIGV[x]) for x in s[:exp] if x in DIGV)
        e = "".join(str(DIGV[x]) for x in s[exp + 1:] if x in DIGV)
        val = float(mant or "0") * 10 ** (int(e or "0") * (-1 if s[exp] == "bu" else 1))
        txt = _texte_nombre(val if val != int(val) else int(val))
    elif any(x in POW for x in s):
        total, group, last, inverse = 0, 0, 0, False
        for x in s:
            if x == "be":
                inverse = True
            elif x in DIGV:
                last = DIGV[x]
            elif inverse:                     # « be gi » : le groupe qui précède, en millièmes
                total += (group + last or 1) / POW[x]      # « be gi » seul = un millième
                group = last = 0
                inverse = False
            elif POW[x] < 1000:
                group += (last or 1) * POW[x]
                last = 0
            else:
                group += last
                total += (group or 1) * POW[x]
                group = last = 0
        v = total + group + last
        txt = _texte_nombre(round(v, 9) if isinstance(v, float) and v != int(v) else int(v))
    elif all(x in DIGV for x in s):
        txt = "".join(str(DIGV[x]) for x in s)
    else:
        return "?" + "-".join(sy)          # nombre mal formé : on le garde tel quel, sans planter
    if dec:
        txt += "," + "".join(str(DIGV[x]) for x in dec if x in DIGV)
    return ("-" if neg else "") + txt


def trame_nom(syl):
    return {"role": syl[0], "nombre": syl[1]} if len(syl) == 2 and syl[1] in VOY else None


def analyser_mot(raw):
    """Un mot écrit -> dict décrivant ce qu'il est (type, racine, trames…)."""
    lettres = re.sub(r"[^\w]", "", raw)
    acc = bool(lettres) and lettres[0].isupper()
    w = raw.lower().replace("-", "")
    m = {"raw": raw, "acc": acc, "w": w}
    if w in (",", ";", ":"):
        return {**m, "type": "virgule"}
    if w in (".", "!", "?"):
        return {**m, "type": "fin"}
    if w == "ʘ":
        return {**m, "type": "ouvreur"}
    if w in ("ǃ", "!"):
        return {**m, "type": "propre"}
    if w in NEG:
        return {**m, "type": "neg", "val": w}
    if w in PHASE:
        return {**m, "type": "phase", "val": w}
    if w in ("ǁa", "ǁe"):
        return {**m, "type": "valence", "val": w}
    if w in PART:
        return {**m, "type": "particule", "val": w}
    sy = syllabes(w)
    n = valeur_nombre(sy)
    if n is not None:
        return {**m, "type": "nombre", "val": n, "sy": sy}
    if len(sy) >= 2 and w.startswith("r") and sy[0] + sy[1] in PRONOMS:
        t = trame_nom(sy[2]) if len(sy) == 3 else None
        return {**m, "type": "pronom", "base": sy[0] + sy[1], **(t or {"role": None, "nombre": None})}
    if len(sy) < 2:
        return {**m, "type": "inconnu"}
    n3 = sy[1].endswith("n") and len(sy[1]) == 3
    racine = sy[0] + (sy[1][:-1] if n3 else sy[1])
    reste = sy[2:]
    if racine in RACINES:
        m.update(racine=racine, info=RACINES[racine])
    elif all(len(x) >= 2 and x[0] not in "bdgvhrʔ" for x in sy):
        # racine absente du lexique mais mot bien formé : on le garde entre « »
        m.update(racine=racine, info={"concept": racine, "classe": "nom", "genre": "m", "fr": f"«{racine}»"},
                 absent=True)
    else:
        return {**m, "type": "inconnu", "racine": racine}
    if n3:
        return {**m, "type": "verbe", **trames_verbe(None, reste)}
    if not reste:
        return {**m, "type": "nue"}
    if len(reste) >= 2:
        return {**m, "type": "verbe", **trames_verbe(reste[0], reste[1:])}
    t = trame_nom(reste[0])
    if not t:
        return {**m, "type": "inconnu"}
    if t["role"] in "wlj":
        return {**m, "type": "nom", **t}
    # une seule syllabe de trame, consonne de personne possible : nom ou verbe selon la place
    return {**m, "type": "ambigu", **t, **trames_verbe(reste[0], [])}


def trames_verbe(c, reste):
    A, B, extra = "ta", "wa", []
    r = list(reste)
    if r and r[0][0] in A_CONS and len(r[0]) == 2:
        A = r.pop(0)
    if r and r[0][0] in B_CONS and len(r[0]) == 2:
        B = r.pop(0)
    return {"C": c, "A": A, "B": B, "extra": r}


def glose_mot(m):
    t = m["type"]
    if t == "nombre":
        return m["val"]
    if t == "neg":
        return "NÉG:" + NEG[m["val"]]
    if t == "phase":
        return "PHASE:" + PHASE[m["val"]][0]
    if t == "valence":
        return "CAUSATIF" if m["val"] == "ǁa" else "RÉCIPROQUE"
    if t == "particule":
        return PART[m["val"]].upper()
    if t in ("ouvreur", "propre", "virgule", "fin"):
        return {"ouvreur": "⟨prop.", "propre": "NOM.PROPRE", "virgule": ",", "fin": ""}[t]
    if t == "pronom":
        p = PRONOMS[m["base"]]
        g = p[3]
        return g + (f".{ROLE_GLOSE.get(m['role'], '?')}.{NOMBRE_GLOSE.get(m['nombre'], '?')}" if m["role"] else "")
    if t == "inconnu":
        return "?" + m.get("racine", m["w"])
    fr = m["info"]["fr"]
    if t == "nue":
        return fr
    if t == "nom":
        return f"{fr}.{ROLE_GLOSE.get(m['role'], '?')}.{NOMBRE_GLOSE.get(m['nombre'], '?')}"
    if t in ("verbe", "ambigu_verbe"):
        c = "il" if m["C"] is None else PERS.get(m["C"], (0, "?", ""))[1]
        tps, ant = A_CONS[m["A"][0]]
        s = f"{fr}.{c}.{tps}{'-' + ant if ant else ''}.{ASP[m['A'][1]]}"
        if m["B"] != "wa":
            s += f".{B_CONS[m['B'][0]]}.{MODE[m['B'][1]]}"
        return s
    if t == "ambigu":
        return f"{fr}.{ROLE_GLOSE.get(m['role'], '?')}.{NOMBRE_GLOSE.get(m['nombre'], '?')}"
    return fr


# ================================================================ 2. la phrase
def decouper(texte):
    t = texte.replace("’", "'")
    # clics tapés au clavier : « ! » isolé suivi d'un mot = ǃ (nom propre), « || » = ǁ, « | » = ǀ
    t = re.sub(r"(?:(?<=\s)|^)!(?=\s*\w)", "ǃ", t)
    t = re.sub(r"(?:(?<=\s)|^)\|\|(?=\w)", "ǁ", t)
    t = re.sub(r"(?:(?<=\s)|^)\|(?=\w)", "ǀ", t)
    t = re.sub(r"([,;:?.!])(?=\s|$)", r" \1 ", t)
    t = re.sub(r"([ʘǃ])", r" \1 ", t)
    return [x for x in t.split() if x]


def fusionner_nombres(mots):
    out = []
    for m in mots:
        if m["type"] == "nombre" and out and out[-1]["type"] == "nombre" and not m["acc"]:
            out[-1]["val"] = valeur_nombre(out[-1]["sy"] + m["sy"])
            out[-1]["sy"] = out[-1]["sy"] + m["sy"]
            out[-1]["raw"] += " " + m["raw"]
        else:
            out.append(m)
    return out


def est_fermeture(m):
    """Mot qui ferme une proposition enchâssée (nipa, pali, miki, malu ou une postposition)."""
    if m is None or m["type"] not in ("nue", "nom", "ambigu"):
        return False
    if m["racine"] in ("nipa", "pali"):
        return m["type"] != "nue" or m["racine"] == "pali"
    return m["type"] == "nue" and m["info"]["classe"] == "outil" and m["info"]["fr"] not in ("et", "ou", "mais",
                                                                                          "oui", "non", "si")


CONNECTEURS = {"et", "ou", "mais", "donc", "puis"}


def est_connecteur(m):
    return m is not None and m["type"] == "nue" and m["info"]["classe"] == "outil" and m["info"]["fr"] in CONNECTEURS


class Analyse:
    def __init__(self, mots):
        self.m = mots
        self.i = 0
        self.notes = []

    def voir(self, k=0):
        j = self.i + k
        return self.m[j] if j < len(self.m) else None

    def apres_particules(self, j):
        while j < len(self.m) and self.m[j]["type"] in ("phase", "valence"):
            j += 1
        return self.m[j] if j < len(self.m) else None

    def est_verbe(self, j, enchassee):
        m = self.m[j]
        if m["type"] == "verbe":
            return True
        if m["type"] != "ambigu" or m["C"] is None or m["C"][0] not in C_CONS:
            return False
        if m.get("racine") in {LEX.get(x) for x in TEMPS_NUS} - {None}:
            return False
        if j and (self.m[j - 1].get("racine"), m.get("racine")) in TEMPS_COMPOSES:
            return False
        # « naki PIti-ta » (lundi), « … matin » après un jour : des moments, pas des verbes
        if j and m["acc"]:
            paire = (self.m[j - 1].get("racine"), m.get("racine"))
            if SORTES_TEMPS.get(paire) in (*JOURS, "midi", "minuit"):
                return False
        if j and m.get("racine") in (LEX.get("matin"), LEX.get("soir")) and self.m[j - 1].get("racine") == LEX.get("jour"):
            return False
        if j and (self.m[j - 1]["type"] == "nombre"
                  or self.m[j - 1].get("racine") in (LEX.get("demain"), LEX.get("hier"))) and m.get("racine") in (LEX.get("matin"), LEX.get("soir"),
                                                                        LEX.get("nuit")):
            return False
        nxt = self.apres_particules(j + 1)
        if nxt is None or nxt["type"] in ("virgule", "fin", "particule") or est_connecteur(nxt):
            return True
        if enchassee and (est_fermeture(nxt) or nxt["acc"]):
            return True
        return False

    def proposition(self, enchassee=False):
        """Lit les éléments jusqu'au verbe (inclus) ; renvoie un dict de proposition."""
        items = []
        while self.i < len(self.m):
            m = self.m[self.i]
            t = m["type"]
            if t in ("virgule", "fin") or (est_connecteur(m) and not items):
                break
            if t == "ouvreur":
                self.i += 1
                sub = self.proposition(enchassee=True)
                nxt = self.voir()
                if est_fermeture(nxt):
                    sub["sorte"] = nxt["info"]["fr"] if nxt["racine"] != "pali" else "que"
                    if nxt["racine"] == "nipa":
                        sub["sorte"] = "quand"
                    sub["fermeture"] = nxt
                    self.i += 1
                else:
                    sub["sorte"] = "relative"
                items.append({"k": "sub", "p": sub})
                continue
            if t == "propre":
                self.i += 1
                nom = []
                while self.i < len(self.m):
                    x = self.m[self.i]
                    if x.get("racine") in CATS and x["type"] in ("nom", "ambigu") and (x["acc"] or nom):
                        break
                    if x["type"] in ("virgule", "fin"):
                        break
                    nom.append(x["raw"])
                    self.i += 1
                cat = self.voir()
                if cat is not None and cat.get("racine") in CATS:
                    items.append({"k": "np", "propre": " ".join(nom), "cat": cat["racine"], "role": cat["role"],
                                  "nombre": cat["nombre"], "mot": cat})
                    self.i += 1
                else:
                    items.append({"k": "np", "propre": " ".join(nom), "cat": "lama", "role": "w", "nombre": "a"})
                continue
            if self.est_verbe(self.i, enchassee):
                v = dict(m)
                v["type"] = "verbe"
                self.i += 1
                parts = []
                while self.voir() is not None and self.voir()["type"] in ("phase", "valence"):
                    parts.append(self.voir()["val"])
                    self.i += 1
                return {"items": items, "verbe": v, "parts": parts}
            if t == "particule" and items:
                self.notes.append(f"particule {m['raw']} au milieu de la phrase")
            items.append({"k": "mot", "m": m})
            self.i += 1
        return {"items": items, "verbe": None, "parts": []}

    def phrase(self):
        """Une phrase = particules + propositions reliées par une virgule ou un connecteur."""
        parts = []
        while self.voir() is not None and self.voir()["type"] == "particule":
            parts.append(self.voir()["val"])
            self.i += 1
        props = []
        lien = None
        while self.i < len(self.m):
            m = self.voir()
            if m["type"] == "fin":
                self.i += 1
                break
            if m["type"] == "virgule":
                lien = lien or ","
                self.i += 1
                continue
            if est_connecteur(m):
                lien = m["info"]["fr"]
                self.i += 1
                continue
            p = self.proposition()
            if not p["items"] and p["verbe"] is None:
                self.i += 1
                continue
            p["lien"] = lien
            lien = None
            props.append(p)
        return parts, props


# ================================================================ heures, jours, dates
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
# têtes dont le nombre placé après est toujours un rang (une heure, un jour, un mois, une année)
TETES_A_RANG = {r for r in (LEX.get(x) for x in ("heure", "jour", "mois", "année")) if r}
# composés du temps : (racine précisante..., tête) -> sorte
SORTES_TEMPS = {tuple(chercher(a) + chercher(b)): sorte for a, b, sorte in
                (("petit", "heure", "minute"), ("milieu", "jour", "midi"),
                 ("milieu", "nuit", "minuit"), ("après", "midi", "après-midi"))
                if chercher(a) and chercher(b)}
SORTES_TEMPS.update({tuple(COMPOSES[j]["parties"]): j for j in JOURS if j in COMPOSES})
SORTES_TEMPS.update({(LEX[m],): m for m in ("jour", "mois", "année", "heure", "matin", "soir", "nuit", "demain", "hier") if m in LEX})
PERIODES = {"matin": "du matin", "soir": "du soir", "après-midi": "de l'après-midi", "nuit": "de la nuit"}


def moment(g):
    """(sorte, rang, mots précisants utilisés) si le groupe dit une heure, un jour ou une date."""
    if g["g"] != "np" or g.get("propre") or g.get("role") not in ("t", "w") or g.get("coord") or g.get("postpos"):
        return None
    mods = [x for k, x in g["mods"] if k == "nue"]
    if len(mods) != len(g["mods"]):
        return None
    parties = tuple(x["racine"] for x in mods) + (g["m"].get("racine"),)
    sorte = SORTES_TEMPS.get(parties)
    if not sorte:
        return None
    rang = int(g["rang"]) if str(g.get("rang") or "").isdigit() else None
    return sorte, rang


def texte_moment(m, role):
    """Ensemble des éléments d'un moment -> français (« mercredi 2 octobre à 8 heures 45 du soir »)."""
    d = dict(m)
    date, heure = [x for x in ("demain", "hier") if x in d], []
    date += [j for j in JOURS if j in d]
    mois = MOIS[d["mois"] - 1] if d.get("mois") and 1 <= d["mois"] <= 12 else None
    if d.get("jour"):
        n = "1er" if d["jour"] == 1 else str(d["jour"])
        date.append(n if date else f"le {n}")
    if mois:
        date.append(mois if date or role == "w" else f"en {mois}")
    if d.get("année"):
        date.append(str(d["année"]) if date or role == "w" else f"en {d['année']}")
    if "midi" in d or "minuit" in d:
        heure.append("midi" if "midi" in d else "minuit")
    elif d.get("heure") is not None:
        heure.append(f"{d['heure']} heure{'s' if d['heure'] > 1 else ''}")
    minutes = d.get("minute")
    if minutes is not None:
        if heure:
            heure.append("et quart" if minutes == 15 else "et demie" if minutes == 30 else str(minutes))
        else:
            heure.append(f"{minutes} minutes")
    periode = next((x for x in PERIODES if x in d), None)
    if periode:
        if heure:
            heure.append(PERIODES[periode])
        else:
            date.append(periode)
    if heure and role == "t":
        heure.insert(0, "à")
    return " ".join(date + heure)


def fusionner_moments(groupes):
    """Réunit les groupes de temps qui se suivent en un seul, déjà écrit en français."""
    out, i = [], 0
    while i < len(groupes):
        g = groupes[i]
        suite = []
        while i < len(groupes) and (x := moment(groupes[i])) and groupes[i].get("role") == g.get("role")                 and x[0] not in dict(suite):
            suite.append(x)
            i += 1
        precis = any(r is not None or s in ("midi", "minuit", *JOURS) for s, r in suite)             or (len(suite) > 1 and suite[0][0] in ("demain", "hier"))
        if precis:
            out.append({"g": "np", "m": g["m"], "role": g["role"], "nombre": "a", "mods": [],
                        "temps": texte_moment(suite, g["role"]), "sortes": [s for s, _ in suite]})
        else:
            out.append(g)
            i += 1 if not suite else 1 - len(suite)
    return out


# ================================================================ groupes nominaux
def grouper(items, verbe=None):
    """Éléments à plat -> groupes nominaux (avec leurs précisions) + reste (adverbes, négation…)."""
    out, attente = [], []
    coord = None
    for idx, it in enumerate(items):
        if it["k"] == "sub":
            if it["p"]["sorte"] == "relative":
                attente.append(("rel", it["p"]))
            else:
                out.append({"g": "sub", "p": it["p"]})
            continue
        if it["k"] == "np":
            gn = {"g": "np", "propre": it["propre"], "cat": it["cat"], "role": it["role"],
                  "nombre": it["nombre"], "mods": []}
            gn["mods"], attente = attente, []
            if coord and out and out[-1]["g"] == "np" and out[-1].get("role") == gn["role"]:
                out[-1].setdefault("coord", []).append((coord, gn))
                coord = None
                continue
            # apposition : « mon ami ǃ Mathieu LAma-la »
            if out and out[-1]["g"] == "np" and out[-1]["role"] == gn["role"] and it["cat"] == "lama" \
                    and not out[-1].get("propre"):
                out[-1]["appos"] = it["propre"]
                continue
            out.append(gn)
            continue
        m = it["m"]
        t = m["type"]
        if t in ("nom", "ambigu", "pronom"):
            gn = {"g": "np", "m": m, "role": m.get("role"), "nombre": m.get("nombre"), "mods": attente}
            attente = []
            if coord and out and out[-1]["g"] == "np" and out[-1].get("role") == gn["role"]:
                out[-1].setdefault("coord", []).append((coord, gn))     # « X-wi tapi Y-wi »
                coord = None
                continue
            coord = None
            out.append(gn)
            continue
        if t == "nue" and m["info"]["classe"] == "outil" and m["info"]["fr"] in ("et", "ou") \
                and out and out[-1]["g"] == "np" and not attente:
            coord = m["info"]["fr"]
            continue
        if t == "nombre":
            # après un nom et sans nom derrière : rang (ordinal) ; sinon quantité du nom suivant
            suivant = nom_suit(items, idx)
            temporel = out and out[-1]["g"] == "np" and not out[-1].get("propre") and not attente                 and out[-1].get("role") in ("t", "w") and "rang" not in out[-1]                 and out[-1]["m"].get("racine") in TETES_A_RANG and (moment(out[-1]) or ("",))[0] not in JOURS
            if (temporel or not suivant) and out and out[-1]["g"] == "np" and not out[-1].get("propre"):
                out[-1]["rang"] = m["val"]
                continue
            attente.append(("nombre", m))
            continue
        if t == "nue":
            cl = m["info"]["classe"]
            if cl == "outil" and out and out[-1]["g"] == "np" and m["info"]["fr"] not in CONNECTEURS \
                    and not attente and m["info"]["fr"] not in ("oui", "non", "aussi", "très", "seulement", "trop",
                                                                 "assez", "presque", "donc"):
                out[-1]["postpos"] = m["info"]["fr"]
                continue
            attente.append(("nue", m))
            continue
        if t == "neg":
            out.append({"g": "neg", "val": m["val"]})
            continue
        out.append({"g": "autre", "m": m})
    # ce qui reste en attente avant le verbe : adverbes (ou précisions du verbe composé)
    for k, x in attente:
        if k == "nue":
            out.append({"g": "adv", "m": x})
        elif k == "rel":
            out.append({"g": "sub", "p": {**x, "sorte": "que"}})
        elif k == "nombre":
            out.append({"g": "adv", "nombre": x})
    # possesseur : un groupe en k suivi d'un autre groupe nominal (sauf « X-ka … tukin » = X a …)
    res = []
    avoir = verbe is not None and verbe.get("racine") == LEX.get("exister")
    for g in out:
        if g["g"] == "np" and res and res[-1]["g"] == "np" and res[-1]["role"] == "k" \
                and not res[-1].get("postpos") and (not avoir or g["role"] != "w"):
            poss = res.pop()
            # « ʘ … RIpa-ka sapa-la » : la relative va au nom possédé ; les racines nues restent
            # au possesseur (« tufa LAma-ka » = de l'ermite, composé seul + personne)
            g["mods"] = [x for x in poss["mods"] if x[0] == "rel"] + g["mods"]
            poss["mods"] = [x for x in poss["mods"] if x[0] != "rel"]
            g["possesseur"] = poss
        res.append(g)
    return fusionner_moments(res)


def nom_suit(items, idx):
    for it in items[idx + 1:]:
        if it["k"] == "np":
            return False    # nom propre : jamais compté
        if it["k"] == "mot":
            t = it["m"]["type"]
            if t in ("nom", "ambigu", "pronom"):
                return True
            if t in ("nue", "nombre"):
                continue
            return False
        if it["k"] == "sub":
            continue
    return False


# ================================================================ 3. le français
def pluriel(mot):
    if mot in PLURIEL_IRREG:
        return PLURIEL_IRREG[mot]
    if " " in mot:
        a, b = mot.split(" ", 1)
        return pluriel(a) + " " + b
    if mot.endswith(("s", "x", "z")):
        return mot
    if mot.endswith(("eau", "au", "eu")):
        return mot + "x"
    if mot.endswith("al"):
        return mot[:-2] + "aux"
    return mot + "s"


def feminin(adj):
    if adj in ADJ_FEM:
        return ADJ_FEM[adj]
    if adj.endswith("e"):
        return adj
    for a, b in (("eux", "euse"), ("if", "ive"), ("er", "ère"), ("el", "elle"), ("en", "enne"), ("on", "onne"),
                 ("et", "ette"), ("eil", "eille"), ("ul", "ule")):
        if adj.endswith(a):
            return adj[: -len(a)] + b
    return adj + "e"


def accorder(adj, genre, nombre):
    a = feminin(adj) if genre == "f" else adj
    if nombre == "p":
        if not a.endswith(("s", "x")):
            a = a[:-2] + "aux" if a.endswith("al") and genre != "f" else a + ("x" if a.endswith("eau") else "s")
    return a


def adverbe(adj):
    if adj in ADVERBES:
        return ADVERBES[adj]
    f = feminin(adj)
    if f.endswith("ante") or f.endswith("ente"):
        return f[:-3] + "mment"
    return f + "ment"


def elider(txt):
    txt = re.sub(r"\s+", " ", txt)
    txt = txt.replace("' ", "'")
    txt = re.sub(r"\b([jmtsldn]e|qu?e|la) (?=[aeiouyéèêàâîôûœ]|h(?!aut))", lambda m: m.group(1)[:-1] + "'", txt)
    txt = re.sub(r"\bsi (ils?)\b", r"s'\1", txt)
    for a, b in ((r"\bde le\b", "du"), (r"\bà le\b", "au"), (r"\bde les\b", "des"), (r"\bà les\b", "aux"),
                 (r"\bde des\b", "de"), (r"\bde du\b", "du")):
        txt = re.sub(a, b, txt)
    return re.sub(r"\s+", " ", txt).replace(" ,", ",").strip()


def nom_fr(r):
    """Racine -> (mot français, genre)."""
    info = RACINES.get(r) or {"fr": f"«{r}»", "genre": "m"}   # racine absente du lexique : on la garde telle quelle
    return info["fr"], info.get("genre") or "m"


def gn_simple(g):
    """Racine de tête et précisions d'un groupe, en reconnaissant les composés (aube = début+jour)."""
    m = g["m"]
    tete = m["racine"]
    mods = [x for k, x in g["mods"] if k == "nue"]
    # composé : les dernières racines nues juste avant la tête
    for n in range(min(3, len(mods)), 0, -1):
        cle = tuple(x["racine"] for x in mods[-n:]) + (tete,)
        if cle in INVERSE_COMPOSES:
            # un groupe nominal : on préfère le composé nom (« calcul ») au verbe (« calculer »)
            mot = INVERSE_CLASSE.get((cle, "nom")) or INVERSE_CLASSE.get((cle, "qualité")) or INVERSE_COMPOSES[cle]
            info = COMPOSES.get(mot.lower(), {})
            reste = [x for x in g["mods"] if not (x[0] == "nue" and x[1] in mods[-n:])]
            return mot, info.get("genre") or "m", reste
    info = m["info"]
    if info["classe"] == "verbe":
        mot = INVERSE_CLASSE.get(((tete,), "nom"))
        if mot:
            return mot, COMPOSES[mot]["genre"] or "m", g["mods"]
    return info["fr"], info.get("genre") or "m", g["mods"]


class Francais:
    def __init__(self):
        self.notes = []
        self.mentions = set()   # racines déjà nommées dans le texte : « des oiseaux… les oiseaux »
        self.negation = False   # proposition niée : « pas de pain », « pas d'oiseaux »
        self.exclamation = False  # phrase en hi : « Vivement que… ! »

    def noter(self, txt):
        if txt not in self.notes:
            self.notes.append(txt)

    # ---------------------------------------------------------------- groupe nominal
    def gn(self, g, fonction="obj", avec_article=True):
        """Groupe nominal -> (texte, personne 0-5, genre, nombre 's'/'p', est_pronom)."""
        if g.get("temps"):
            return g["temps"], 2, "m", "s", False
        if g.get("role") == "t" and g.get("m") and g["m"].get("type") != "pronom" and not g.get("propre")                 and gn_simple(g)[0] in ("bientôt", "longtemps", "autrefois"):
            return gn_simple(g)[0], 2, "m", "s", False
        if "propre" in g:
            cat = g["cat"]
            nom = NOMS_PAR_API.get((cat, g["propre"])) or nom_lisible(g["propre"])
            if cat in ("lajo", "mejo"):
                nombre = next((x["val"] for k, x in g["mods"] if k == "nombre"), None)
                pl = "p" if g["nombre"] in ("e", "i", "u") else "s"
                nom = pluriel(nom) if pl == "p" else nom
                if nombre is not None:
                    nom = f"{nombre} {nom}"
                elif avec_article:
                    nom = f"{self.det('m', pl, g['nombre'], nom)} {nom}"
                return nom, 5 if pl == "p" else 2, "m", pl, False
            if g["cat"] in ("nuka",) and fonction in ("p", "f"):
                return "en " + nom, 2, "f", "s", False
            for lien, autre in g.get("coord", []):
                nom += f" {lien} " + self.gn(autre, fonction)[0]
            return nom, (5 if g.get("coord") else 2), "m", ("p" if g.get("coord") else "s"), False
        m = g["m"]
        nb = g.get("nombre") or "a"
        pl = "p" if nb in ("i", "u", "e") else "s"
        if m["type"] == "pronom":
            p = PRONOMS[m["base"]]
            pl = "p" if p[0] >= 3 else "s"
            return {"sujet": p[2], "obj": p[4], "dat": p[5]}.get(fonction, p[3]), p[0], p[1], pl, True
        info = m["info"]
        if info["classe"] == "corrélatif":
            return info["fr"], 2, "m", "s", True
        fr, genre, mods = gn_simple(g)
        if len(mods) < len(g["mods"]):
            n = len(g["mods"]) - len(mods)
            parts = [x["info"]["fr"] for k, x in g["mods"] if k == "nue"][-n:] + [info["fr"]]
            self.noter(f"« {fr} » est un composé ({' + '.join(parts)}) ; il peut aussi se lire mot à mot")
        if info["classe"] in ("verbe", "qualité") and fr == info["fr"]:   # vitesse <- rapide
            fr = self.nom_de_verbe(m["racine"], fr)
            genre = COMPOSES.get(fr, {}).get("genre") or genre
        # précisions
        avant, apres, nombre_txt, possesseur, rels, demonstratif = [], [], None, None, [], None
        sup = False
        for i, (k, x) in enumerate(mods):
            if k == "nombre":
                nombre_txt = x["val"]
                if (i > 0 and mods[i - 1][0] == "nue") and m["acc"] and not x["acc"]:
                    sup = True      # « tupu ve TIju-la » : le plus grand fruit
                continue
            if k == "rel":
                rels.append(x)
                continue
            r = x["racine"]
            cl = x["info"]["classe"]
            if cl == "corrélatif" and r in ("nuna", "mina", "nutu", "mitu"):
                demonstratif = True
                continue
            if cl == "qualité":
                adj = accorder(x["info"]["fr"], genre, pl)
                (avant if x["info"]["fr"] in ADJ_AVANT else apres).append(adj)
            elif cl == "nom":
                apres.append("de " + self.article(*nom_fr(r), "s", "a"))
            else:
                apres.append(x["info"]["fr"])
        if sup and nombre_txt == "1":
            nombre_txt = None
            avant = ["plus " + " ".join(avant)] if avant else avant
            if not avant and apres:
                apres = ["le plus " + apres[0]] + apres[1:]
        tete = pluriel(fr) if pl == "p" and nb != "o" else fr
        noyau = " ".join(avant + [tete] + apres)
        # déterminant
        if g.get("possesseur") is not None:
            pg = g["possesseur"]
            if pg.get("m") and pg["m"]["type"] == "pronom":
                poss = PRONOMS[pg["m"]["base"]][6]
                det = poss[2] if pl == "p" else poss[1] if genre == "f" and not VOYELLE_INIT.match(noyau) else poss[0]
                if nb == "e" and fr not in PAIRES_PL and pluriel(fr) not in PAIRES_PL:
                    noyau = "deux " + noyau           # « ripa-ka wili-we » : mes deux frères
                txt = f"{det} {noyau}"
            else:
                ptxt = self.gn(pg, "obj")[0]
                txt = f"{self.det(genre, pl, nb, noyau)} {noyau} de {ptxt}"
        elif demonstratif:
            txt = ("ces" if pl == "p" else "cette" if genre == "f" else "cet" if VOYELLE_INIT.match(noyau) else "ce") \
                + " " + noyau
        elif nombre_txt is not None:
            if nombre_txt == "1" and self.negation and fonction == "avoir":
                txt = ("d'" if VOYELLE_INIT.match(noyau) else "de ") + noyau     # je n'ai pas de chat
            elif nombre_txt == "1":
                txt = ("une " if genre == "f" else "un ") + noyau
            elif "/" in nombre_txt or "," in nombre_txt and abs(float(nombre_txt.replace(",", ".").lstrip("?") or 0)) < 2:
                txt = f"{nombre_txt} {noyau}"          # 0,3 litre, 1/2 fruit : singulier sous 2
            else:
                pl = "p"
                tete = pluriel(fr)
                noyau = " ".join([accorder(x["info"]["fr"], genre, "p") for k, x in mods if k == "nue"
                                  and x["info"]["classe"] == "qualité" and x["info"]["fr"] in ADJ_AVANT]
                                 + [tete] + [accorder(x["info"]["fr"], genre, "p") for k, x in mods if k == "nue"
                                             and x["info"]["classe"] == "qualité"
                                             and x["info"]["fr"] not in ADJ_AVANT])
                txt = f"{EN_LETTRES.get(nombre_txt, nombre_txt)} {noyau}"
        elif fr in TEMPS_NUS:
            txt = fr
        elif avec_article:
            d = self.det(genre, pl, nb, noyau)
            # Pas d'article dans la langue : un pluriel objet nommé pour la première fois se lit
            # « des » (j'ai vu des oiseaux), un nom déjà cité « les » (les oiseaux chantaient).
            premier = m.get("racine") not in self.mentions
            if fonction in ("obj", "avoir") and not rels and not demonstratif and (
                    nb == "o" or (nb == "i" and premier) or (nb == "a" and premier and self.negation
                                                             and fonction == "avoir")):
                if self.negation:
                    d = "d'" if VOYELLE_INIT.match(noyau) else "de"
                elif nb == "i":
                    d = "des"
            txt = f"{d} {noyau}".replace("' ", "'")
        else:
            txt = noyau
        if g.get("rang"):
            if m["racine"] == LEX.get("mois") and g["rang"].isdigit() and 1 <= int(g["rang"]) <= 12:
                txt = MOIS[int(g["rang"]) - 1]
                g["_mois"] = True
            else:
                n = int(g["rang"]) if g["rang"].isdigit() else 0
                rang = "premier" if n == 1 else f"{g['rang']}e"
                txt = f"{self.det(genre, 's', 'a', rang)} {rang} {noyau}"
        if g.get("appos"):
            txt += " " + nom_lisible(g["appos"])
        for rel in rels:
            txt += " " + self.relative(rel)
        for lien, autre in g.get("coord", []):
            txt += f" {lien} " + self.gn(autre, fonction)[0]
            pl = "p"
        if m.get("racine"):
            self.mentions.add(m["racine"])
        return txt, (5 if pl == "p" else 2), genre, pl, False

    def det(self, genre, pl, nb, suite):
        if nb == "o":
            return "de l'" if VOYELLE_INIT.match(suite) else "de la" if genre == "f" else "du"
        if nb == "e":
            return "les" if suite.split()[-1] in PAIRES_PL else "les deux"
        if pl == "p":
            return "les"
        if VOYELLE_INIT.match(suite) and suite.split()[0] not in H_ASPIRE:
            return "l'"
        return "la" if genre == "f" else "le"

    def article(self, fr, genre, pl, nb):
        return f"{self.det(genre, pl, nb, fr)} {fr}".replace("' ", "'")

    @staticmethod
    def nom_de_verbe(r, fr):
        """Racine de verbe employée comme nom : on cherche un nom composé qui y renvoie (vivre -> vie)."""
        for mot, c in COMPOSES.items():
            if c["classe"] == "nom" and c["parties"] == [r]:
                return mot
        return fr

    def complement(self, g, verbe_fr):
        """Groupe nominal non sujet -> (texte, place) ; place = 'clitique', 'objet' ou 'circ'."""
        role = g.get("role")
        if g.get("temps"):
            return g["temps"], "circ"
        if g.get("postpos"):
            t = self.gn(g, "ton")[0]
            return f"{g['postpos']} {t}", "circ"
        if g.get("m") and g["m"]["type"] == "pronom":
            if role == "l":
                return self.gn(g, "obj")[0], "clitique"
            if role == "s" and verbe_fr in DATIF:
                return self.gn(g, "dat")[0], "clitique"
        if role == "l":
            return self.gn(g, "obj")[0], "objet"
        lieu_rel = g.get("m") and g["m"].get("info") and (LIEUX_REL.get(gn_simple(g)[0])
                                                          or LIEUX_REL.get(g["m"]["info"]["fr"]))
        if lieu_rel and role in ("t", "s", "p", "f"):
            if g.get("possesseur") is not None:
                pg = g["possesseur"]
                pt = self.gn(pg, "ton" if pg.get("m") and pg["m"]["type"] == "pronom" else "obj")[0]
                return elider(f"{lieu_rel[0]} {pt}"), "circ"
            return lieu_rel[1], "circ"
        if role == "w":
            return self.gn(g, "obj")[0], "objet"
        if role == "t" and g.get("m") and g["m"].get("info", {}).get("fr") in NOMS_TEMPS | TEMPS_NUS:
            t = self.gn(g, "t")[0]
            if g.get("_mois"):
                return "en " + t, "circ"
            if gn_simple(g)[0] in ("longtemps", "bientôt", "autrefois"):
                return gn_simple(g)[0], "circ"
            if g.get("rang") or gn_simple(g)[0] != g["m"]["info"]["fr"] or g["m"]["info"]["fr"] == "heure":
                return elider("à " + t), "circ"
            return t, "circ"
        mouv = verbe_fr in MOUVEMENT
        lieu_a = bool(g.get("m")) and g["m"].get("info", {}).get("fr") in LIEUX_A
        poser = verbe_fr in ("mettre", "poser", "jeter", "tomber", "monter", "lever", "placer")
        prep = {"p": "dans", "f": "dans", "m": "de" if mouv else "hors de",
                "t": "à" if lieu_a else "sur",
                "s": "sur" if poser and not lieu_a else "à" if verbe_fr in DATIF or mouv else "vers", "n": "depuis", "k": "chez", "x": "chez",
                "ŋ": "de chez", "j": "avec"}.get(role, "")
        txt, *_ = self.gn(g, "ton" if g.get("m") and g["m"]["type"] == "pronom" else role)
        if txt.startswith("en "):
            if role in ("m", "ŋ", "n"):
                return "de " + txt[3:], "circ"
            return txt, "circ"
        if g.get("propre") and role in ("p", "f", "t", "s"):
            prep = "à"
        return f"{prep} {txt}".strip(), "circ"

    def relative(self, p):
        """Proposition relative : sans sujet exprimé -> « qui » ; sinon « que »."""
        a_sujet = any(g["g"] == "np" and g.get("role") == "w" for g in grouper(p["items"], p["verbe"])) \
            or (p["verbe"] and p["verbe"]["C"] not in (None, "ka", "ki", "xa", "xi"))
        corps = self.proposition(p, relative=True)
        return ("que " if a_sujet else "qui ") + corps

    # ---------------------------------------------------------------- verbe
    def verbe_fr(self, v, parts, adverbes):
        """Racine du verbe (+ précisions et particules) -> (infinitif, pronominal, copule-adjectif, causatif)."""
        r = v["racine"]
        info = v["info"]
        mods = [x["racine"] for x in adverbes if x.get("racine")]
        # composé verbal (blanchir = blanc+devenir, enseigner = apprendre+ǁa)
        for n in range(min(2, len(mods)), -1, -1):
            for avec_parts in (True, False):
                cle = tuple(mods[len(mods) - n:]) + (r,) + (tuple(parts) if avec_parts else ())
                if len(cle) > 1 and (cle, "verbe") in INVERSE_CLASSE:
                    mot = INVERSE_CLASSE[(cle, "verbe")]
                    restants = parts if not avec_parts else []
                    lit = " + ".join(RACINES[x]["fr"] if x in RACINES else x for x in cle)
                    self.noter(f"« {mot} » est un composé ({lit}) ; il peut aussi se lire mot à mot")
                    pron = mot.startswith(("se ", "s'"))
                    inf = mot[3:] if mot.startswith("se ") else mot[2:] if mot.startswith("s'") else mot
                    return inf, pron, None, restants, n
        if info["classe"] == "qualité":
            return "être", False, info["fr"], parts, 0
        if info["classe"] == "nom":
            if r in VERBE_DE_NOM:
                mot = VERBE_DE_NOM[r]
                if mot in ("appeler", "nommer"):
                    return "appeler", True, None, parts, 0
                return mot, False, None, parts, 0
            return "être", False, ("NOM", r), parts, 0
        fr = info["fr"]
        if info["concept"].startswith("exister"):
            return "exister", False, None, parts, 0
        if fr.startswith("se "):
            return fr[3:], True, None, parts, 0
        if fr.startswith("s'"):
            return fr[2:], True, None, parts, 0
        if fr == "être couché":
            return "être couché", False, None, parts, 0
        return fr, False, None, parts, 0

    # trame A -> (temps du premier verbe, verbes d'appui [(verbe, liaison vers la suite)], adverbe)
    # Le français n'a pas d'aspect perfectif hors du passé simple : -a et -i se rendent pareil.
    TRAME_A = {
        "p": {"a": ("passé composé", [], None), "i": ("passé composé", [], None),
              "e": ("imparfait", [], None), "o": ("plus-que-parfait", [("finir", "de")], None),
              "u": ("imparfait", [], "d'habitude")},
        "t": {"a": ("présent", [], None), "i": ("présent", [], None),
              "e": ("présent", [("être", "en train de")], None), "o": ("passé composé", [("finir", "de")], None),
              "u": ("présent", [], "d'habitude")},
        "k": {"a": ("futur", [], None), "i": ("futur", [], None),
              "e": ("futur", [("être", "en train de")], None), "o": ("futur antérieur", [("finir", "de")], None),
              "u": ("futur", [], "régulièrement")},
        "f": {"a": ("plus-que-parfait", [], None), "i": ("plus-que-parfait", [], None),
              "e": ("plus-que-parfait", [("être", "en train de")], None), "o": ("plus-que-parfait", [], None),
              "u": ("imparfait", [("avoir", "l'habitude de")], None)},
        "s": {"a": ("passé composé", [], None), "i": ("passé composé", [], None),
              "e": ("passé composé", [("être", "en train de")], None), "o": ("passé composé", [], None),
              "u": ("passé composé", [], "souvent")},
        "x": {"a": ("futur antérieur", [], None), "i": ("futur antérieur", [], None),
              "e": ("futur antérieur", [("être", "en train de")], None), "o": ("futur antérieur", [], None),
              "u": ("futur antérieur", [], "souvent")},
        "m": {"a": ("imparfait", [("aller", "")], None), "i": ("imparfait", [("aller", "")], None),
              "e": ("imparfait", [("aller", ""), ("être", "en train de")], None),
              "o": ("imparfait", [("aller", ""), ("avoir fini", "de")], None),
              "u": ("imparfait", [("aller", "")], "régulièrement")},
        "n": {"a": ("présent", [("aller", "")], None), "i": ("présent", [("aller", "")], None),
              "e": ("présent", [("aller", ""), ("être", "en train de")], None),
              "o": ("présent", [("aller", ""), ("avoir fini", "de")], None),
              "u": ("présent", [("aller", "")], "régulièrement")},
        "ŋ": {"a": ("futur", [("être", "sur le point de")], None), "i": ("futur", [("être", "sur le point de")], None),
              "e": ("futur", [("être", "sur le point d'être en train de")], None),
              "o": ("futur", [("être", "sur le point d'avoir fini de")], None),
              "u": ("futur", [("être", "sur le point de")], "régulièrement")},
    }

    def temps(self, A):
        """Trame A -> (temps, verbes d'appui, adverbe) ; dans une subordonnée, le futur du passé est un conditionnel
        (« elle m'a dit qu'il pleuvrait ») ; dans la principale, « j'allais manger »."""
        t, appui, adv = self.TRAME_A[A[0]][A[1]]
        if A[0] == "m" and getattr(self, "profondeur", 1) > 1:
            t, appui = "conditionnel", [x for x in appui if x[0] != "aller"]
        return t, list(appui), adv

    def groupe_verbal(self, chaine, temps, p, genre, neg, clitiques, imperatif=False, hypo=False, adv_milieu=None):
        """chaine = [(infinitif, liaison, pronominal)…] ; le premier est conjugué, les autres à l'infinitif."""
        inf0, _, pron0 = chaine[0]
        if hypo:
            temps = {"présent": "conditionnel", "futur": "conditionnel", "passé composé": "conditionnel passé",
                     "passé simple": "conditionnel passé",
                     "imparfait": "conditionnel", "plus-que-parfait": "conditionnel passé",
                     "futur antérieur": "conditionnel passé"}.get(temps, temps)
        refl = {0: "me", 1: "te", 2: "se", 3: "nous", 4: "vous", 5: "se"}[p]
        if inf0 == "être couché":
            inf0, chaine = "être", [("être", "", False)] + [("couché", "", False)] + chaine[1:]
        if imperatif:
            forme = cj.present(inf0, p)
            if p == 1 and inf0.endswith("er") or inf0 == "aller":
                forme = forme.rstrip("s") if forme.endswith("es") or inf0 == "aller" else forme
            if p == 1 and inf0 in ("aller",):
                forme = "va"
            tete = forme + (("-" + {1: "toi", 4: "vous", 3: "nous"}.get(p, "toi")) if pron0 else "")
            reste = " ".join((l + " " if l else "") + inf for inf, l, _ in chaine[1:])
            cl = " ".join(clitiques)
            if neg:
                return f"ne {refl + ' ' if pron0 else ''}{cl + ' ' if cl else ''}{cj.present(inf0, p) if p != 1 else forme} {neg} {reste}".strip()
            cl = " ".join({"me": "moi", "te": "toi"}.get(c, c) for c in clitiques)
            return f"{tete}{'-' + cl.replace(' ', '-') if cl else ''} {reste}".strip()
        conj = cj.conjuguer(inf0, temps, p, genre, pronominal=pron0)
        if " " in conj:
            aux, pp = conj.split(" ", 1)
        else:
            aux, pp = conj, ""
        avant = (refl + " " if pron0 else "") + " ".join(clitiques)
        reste = " ".join(x for x in [pp] + [(l + " " if l else "") + ("se " if pr else "") + inf
                                              for inf, l, pr in chaine[1:]] if x)
        if neg:
            mots = ["ne", avant, aux, neg, adv_milieu, reste]
        else:
            mots = [avant, aux, adv_milieu, reste]
        return " ".join(x for x in mots if x).strip()

    # ---------------------------------------------------------------- proposition
    def proposition(self, p, relative=False, imperatif=False, si=False, sorte=None, reprise=None):
        groupes = grouper(p["items"], p["verbe"])
        v = p["verbe"]
        if (v and v["C"] in ("na", "ne", "ni")) or any(
                (x.get("m") or {}).get("base") in ("runa", "rune", "runi")
                for g in groupes if g["g"] == "np" for x in (g, g.get("possesseur") or {})):
            self.noter("« tu » ou « vous » de mépris : le français ne le rend pas")
        if v is None:
            # proposition sans verbe : on rend les groupes tels quels
            morceaux = []
            if groupes and all(g.get("temps") and g.get("role") == "w" for g in groupes):
                sortes = [x for g in groupes for x in g["sortes"]]
                debut = "il est" if {"heure", "midi", "minuit"} & set(sortes) else "nous sommes"
                return debut + " " + " ".join(g["temps"] for g in groupes)
            for g in groupes:
                if g["g"] == "np":
                    morceaux.append(self.gn(g, "obj")[0])
                elif g["g"] in ("adv",) and g.get("m"):
                    morceaux.append(self.mot_seul(g["m"]))
                elif g["g"] == "sub":
                    morceaux.append(self.sub(g["p"]))
                elif g["g"] == "autre":
                    morceaux.append(self.mot_seul(g["m"]))
            return ", ".join(x for x in morceaux if x)
        adverbes = [g["m"] for g in groupes if g["g"] == "adv" and g.get("m")]
        inf, pron, attribut, parts, n_mods = self.verbe_fr(v, p["parts"], adverbes)
        if n_mods:
            adverbes = adverbes[: len(adverbes) - n_mods]
        # réfléchi : « pata-la juka-ta » (laver son corps) = se laver
        corps = next((g for g in groupes if g["g"] == "np" and g.get("m") and g["m"].get("racine") == LEX.get("corps")
                      and g.get("role") == "l" and not g["mods"] and not g.get("possesseur")), None)
        if corps is not None:
            groupes = [g for g in groupes if g is not corps]
            pron = True
        if not pron and inf in VERBES_CORPS and any(
                g["g"] == "np" and g.get("role") == "l" and g.get("m") and g["m"].get("info")
                and g["m"]["info"]["fr"] in PARTIES_CORPS and not g.get("possesseur") for g in groupes):
            pron = True       # « il se lave les mains »
        neg = next((NEG[g["val"]] for g in groupes if g["g"] == "neg"), None)
        negation_avant, self.negation = self.negation, neg is not None
        self.profondeur = getattr(self, "profondeur", 0) + 1
        try:
            return self._proposition(p, groupes, v, inf, pron, attribut, parts, adverbes, neg, relative,
                                     imperatif, si, reprise)
        finally:
            self.negation = negation_avant
            self.profondeur -= 1

    def _proposition(self, p, groupes, v, inf, pron, attribut, parts, adverbes, neg, relative, imperatif, si,
                     reprise):
        # sujet
        sujet_g = next((g for g in groupes if g["g"] == "np" and g.get("role") == "w"), None)
        possesseur_g = None
        if inf == "exister":
            possesseur_g = next((g for g in groupes if g["g"] == "np" and g.get("role") == "k"), None)
        C = v["C"]
        if C is None:
            pers, pro, genre = 2, "il", "m"
        else:
            pers, pro, genre = PERS.get(C, (2, "il", "m"))
        nombre = "p" if pers >= 3 else "s"
        objets, circ, clitiques, subs_avant, subs_apres = [], [], [], [], []
        if C in ("pe", "te", "ke"):
            circ.append("tous les deux")       # duel : « nous mangeons tous les deux »
        sujet_orig = sujet_g
        if reprise and not any(g["g"] == "np" and g.get("role") == "l" for g in groupes):
            clitiques.append(reprise)      # topique repris : « Quant au livre, mon père l'a écrit »
        if possesseur_g is not None:
            # « ripa-ka … towu-wa tukin » : j'ai un chat
            st, pers, genre, nombre, est_pro = self.gn(possesseur_g, "sujet")
            sujet_txt = st
            inf = "avoir"
            if sujet_g is not None:
                nu = sujet_g.get("m") and sujet_g["m"].get("info", {}).get("fr") in SANS_ARTICLE_AVOIR and not sujet_g["mods"]
                objets.append(self.gn(sujet_g, "avoir", avec_article=not nu)[0])   # « j'ai faim »
            sujet_g = None
        elif inf == "exister" and sujet_g is not None and not any(k == "nombre" for k, _ in sujet_g["mods"]) \
                and not (sujet_g.get("nombre") == "i" and sujet_g.get("m", {}).get("racine") not in self.mentions) \
                and any(g["g"] == "np" and g.get("role") in "pfmtsnkxŋ" for g in groupes if g is not sujet_g):
            # « le chat existe sous la table » : un sujet connu et un lieu -> le chat est sous la table
            inf = "être"
            st, pers_g, genre, nombre, est_pro = self.gn(sujet_g, "sujet")
            pers = pers_g if C in (None, "ki", "xi", "ŋi", "ke", "ka", "xa") else pers
            sujet_txt = st
        elif inf == "exister" and sujet_g is None:
            inf = "être"                 # « muja-ka jeno-ta tukin » : il est au milieu de la forêt
            sujet_txt = pro
        elif inf == "exister":
            sujet_txt = "il"
            pers, genre = 2, "m"
            inf = "avoir"
            if sujet_g is not None:
                objets.append(self.gn(sujet_g, "obj")[0])
                sujet_g = None
            clitiques.append("y")
        elif sujet_g is not None:
            st, pers_g, genre, nombre, est_pro = self.gn(sujet_g, "sujet")
            if C not in (None, "ki", "xi", "ŋi", "ke"):
                pers_g = pers
            pers = pers_g if C in (None, "ki", "xi", "ŋi", "ke", "ka", "xa") else pers
            sujet_txt = st
            m_suj = sujet_g.get("m") or {}
            if m_suj.get("type") == "pronom" and m_suj["base"] not in ("rexa", "rexi") and not relative:
                # pronom sujet écrit alors que le verbe porte déjà la personne : insistance
                p_suj = PRONOMS[m_suj["base"]]
                sujet_txt = f"{p_suj[3][:1].upper()}{p_suj[3][1:]}, {p_suj[2]}" if p_suj[2] != "on" else st
        else:
            sujet_txt = pro
        if sujet_txt in ("ils", "elles") and pers < 3:
            pers = 5
        comparatif = None
        for g in groupes:
            if g is sujet_g or g is possesseur_g or g is sujet_orig:
                continue
            if g["g"] == "np":
                if g.get("role") == "n" and attribut:
                    comparatif = self.gn(g, "ton")[0]
                    continue
                txt, place = self.complement(g, inf)
                if place == "clitique":
                    clitiques.append(txt)
                elif place == "objet":
                    objets.append(txt)
                else:
                    circ.append(txt)
            elif g["g"] == "sub":
                s = g["p"]
                if s["sorte"] in ("que",) and inf in VERBES_INF and self.meme_sujet(s, pers):
                    objets.append(self.but({**s, "sorte": VERBES_INF[inf]}, pers, sujet_txt).strip())
                elif s["sorte"] in ("que",):
                    objets.append("que " + self.proposition(s))
                elif s["sorte"] in ("pour", "sans"):
                    subs_apres.append(self.but(s, pers, sujet_txt))
                else:
                    subs_avant.append(self.sub(s))
            elif g["g"] == "adv" and g.get("nombre"):
                circ.append(g["nombre"]["val"])
        # ne … rien / personne / jamais
        negs_corr = {"rien", "personne", "jamais", "nulle part"}
        if not neg and any(o.split(" ")[0] in negs_corr for o in objets + circ):
            neg = ""
        if not neg and sujet_txt in negs_corr:
            neg = ""
        adv_txt = []
        for a in adverbes:
            cl = a["info"]["classe"]
            fr = a["info"]["fr"]
            if cl == "corrélatif":
                if fr in negs_corr:
                    neg = neg if neg else ""
                    neg = fr if neg == "" else neg
                    continue
                adv_txt.append(fr)
            elif cl == "qualité":
                adv_txt.append(adverbe(fr))
            elif cl == "outil":
                adv_txt.append(fr)
            else:
                adv_txt.append(self.mot_seul(a))
        # trames A et B
        temps, appui, adv_temps = self.temps(v["A"])
        evid, mode = v["B"][0], v["B"][1]
        if isinstance(attribut, str) and attribut in METEO and sujet_g is None and C is None \
                and possesseur_g is None:
            inf = "faire"                     # « kawin » : il fait chaud
        chaine = [(inf, "", pron)]
        if attribut is not None:
            if isinstance(attribut, tuple):
                n_fr, n_genre = nom_fr(attribut[1])
                chaine = [("être", "", False)]
                attr_txt = ("une " if n_genre == "f" else "un ") + n_fr
            else:
                attr_txt = accorder(attribut, genre, nombre)
                if comparatif:
                    attr_txt = f"plus {attr_txt} que {comparatif}"
            objets.insert(0, attr_txt)
        for x in parts:
            if x in PHASE:
                verbe, lien = PHASE[x]
                chaine = [(verbe[3:] if verbe.startswith("se ") else verbe, "", verbe.startswith("se "))] + \
                    [(i, lien if k == 0 else l, pr) for k, (i, l, pr) in enumerate(chaine)]
            elif x == "ǁa":
                chaine = [("faire", "", False)] + chaine
            elif x == "ǁe":
                circ.append("l'un l'autre")     # réciproque : « ils se voient l'un l'autre »
                chaine = [(chaine[0][0], chaine[0][1], True)] + chaine[1:]
        if mode == "i" and appui and appui[0][0] == "aller":
            appui = appui[1:]             # « que je rentre bientôt » : le souhait porte déjà l'avenir
        if chaine[0][0] == "être":        # un état (« être heureux ») : ni « en train de » ni « finir de »
            appui = [(v_, "sur le point de") if "sur le point" in l_ else (v_, l_) for v_, l_ in appui
                     if v_ not in ("finir", "avoir fini") and "en train" not in l_ or "sur le point" in l_]
            appui = [x for x in appui if not (x[0] == "être" and "sur le point" not in x[1])]
        if appui:                         # verbes d'appui : « j'allais être en train de manger »
            tete = chaine[0]
            nouvelle = [(appui[0][0], "", False)]
            for k in range(1, len(appui)):
                nouvelle.append((appui[k][0], appui[k - 1][1], False))
            nouvelle.append((tete[0], appui[-1][1], tete[2]))
            chaine = nouvelle + chaine[1:]
        hypo = False
        if mode == "o":
            chaine = [("pouvoir", "", False)] + chaine
        elif mode == "u":
            chaine = [("devoir", "", False)] + chaine
        elif mode == "e":
            hypo = not si
            if si:
                temps = {"futur": "présent", "conditionnel": "imparfait", "futur antérieur": "passé composé",
                         "conditionnel passé": "plus-que-parfait"}.get(temps, temps)
        elif mode == "i":
            temps = "subjonctif"
        adv_milieu = None
        if adv_temps in ("souvent",):
            adv_milieu = adv_temps        # « j'ai souvent mangé »
        elif adv_temps:
            adv_txt.append(adv_temps)
        if neg is None:
            neg_txt = None
        else:
            neg_txt = neg
        vg = self.groupe_verbal(chaine, temps, pers, genre, neg_txt if neg_txt is not None else None, clitiques,
                                imperatif=imperatif, hypo=hypo, adv_milieu=adv_milieu)
        if neg_txt == "":
            vg = "ne " + vg
        corps = [vg] + adv_txt + objets + circ
        if not imperatif and not relative:
            corps = [sujet_txt] + corps
        elif relative and sujet_g is not None:
            corps = [sujet_txt] + corps
        elif relative and C not in (None, "ka", "ki", "xa", "xi"):
            corps = [pro] + corps
        if mode == "i" and not imperatif:
            corps = ["vivement que" if self.exclamation else "pourvu que"] + corps   # hi + souhaité
        if evid == "l":
            corps.append(", paraît-il")
        elif evid == "j":
            corps.append(", apparemment")
        txt = " ".join(x for x in corps if x)
        if subs_avant and relative:
            txt += " " + " ".join(subs_avant)      # dans une relative, « quand… » passe après
        elif subs_avant:
            txt = ", ".join(subs_avant) + ", " + txt
        if subs_apres:
            txt += " " + " ".join(subs_apres)
        return txt

    @staticmethod
    def meme_sujet(s, pers):
        v = s["verbe"]
        if v is None or any(g["g"] == "np" and g.get("role") == "w" for g in grouper(s["items"], v)):
            return False
        return (PERS.get(v["C"], (2,))[0] if v["C"] else 2) == pers

    def but(self, s, pers, sujet_txt):
        """« ʘ maka-pa miki » : pour voir (même sujet) / pour que (sujet différent)."""
        prep = s["sorte"]
        v = s["verbe"]
        if v is None:
            return prep + " " + self.proposition(s)
        sp = PERS.get(v["C"], (2, "il", "m"))[0] if v["C"] else 2
        if sp == pers and not any(g["g"] == "np" and g.get("role") == "w" for g in grouper(s["items"], s["verbe"])):
            groupes = grouper(s["items"], s["verbe"])
            adverbes = [g["m"] for g in groupes if g["g"] == "adv" and g.get("m")]
            inf, pron, attribut, parts, _ = self.verbe_fr(v, s["parts"], adverbes)
            reste = []
            cl = []
            for g in groupes:
                if g["g"] == "np":
                    t, place = self.complement(g, inf)
                    (cl if place == "clitique" else reste).append(t)
                elif g["g"] == "sub":
                    reste.append(self.sub(g["p"]))
            neg = next((NEG[g["val"]] for g in groupes if g["g"] == "neg"), None)
            if attribut and not isinstance(attribut, tuple):
                reste.insert(0, attribut)
            refl = {0: "me", 1: "te", 2: "se", 3: "nous", 4: "vous", 5: "se"}[pers] if pron else ""
            coeur = " ".join(x for x in [("ne pas" if neg and prep != "sans" else ""), refl, " ".join(cl), inf] if x)
            return f"{prep} {coeur} {' '.join(reste)}".strip()
        corps = self.proposition({**s, "verbe": {**v, "B": v["B"][0] + "i"}})
        return f"{prep} que {corps.replace('pourvu que ', '')}"

    def sub(self, s):
        sorte = s["sorte"]
        corps = self.proposition(s, si=sorte == "si")
        if sorte == "quand":
            return "quand " + corps
        if sorte == "parce que":
            return "parce que " + corps
        if sorte in ("pour", "sans"):
            return self.but(s, 2, "")
        if sorte == "que":
            return "que " + corps
        return f"{sorte} {corps}"

    @staticmethod
    def mot_seul(m):
        if m["type"] == "nombre":
            return m["val"]
        if m.get("info"):
            return m["info"]["fr"]
        return f"«{m['raw']}»"

    # ---------------------------------------------------------------- phrase
    def phrase(self, parts, props, reprise=None):
        imperatif = "he" in parts
        self.exclamation = "hi" in parts
        out = []
        for k, p in enumerate(props):
            si = (p["verbe"] is not None and p["verbe"]["B"][1] == "e" and k + 1 < len(props)
                  and props[k + 1].get("lien") == ",")
            txt = self.proposition(p, imperatif=imperatif and p["verbe"] is not None, si=si,
                                   reprise=reprise if k == 0 else None)
            if si:
                txt = "si " + txt
            lien = p.get("lien") or ","
            if out:
                out.append(("," if lien == "," else " " + lien) + " " + txt if lien != "," else ", " + txt)
            else:
                out.append(txt)
        txt = "".join(out)
        txt = elider(txt)
        if not txt:
            return ""
        txt = txt[0].upper() + txt[1:]
        if "ha" in parts:
            if not re.search(r"\b(qui|quoi|où|quand|comment|combien|pourquoi)\b", txt, re.I):
                txt = "Est-ce que " + txt[0].lower() + txt[1:]
                txt = elider(txt)
            return txt + " ?"
        if "hi" in parts or imperatif:
            return txt + " !"
        return txt + "."


# ================================================================ explication mot par mot
ROLE_TXT = {"w": "sujet", "l": "objet", "j": "avec", "k": "possesseur ou « chez »", "x": "vers chez",
            "ŋ": "de chez", "p": "dans (on y est)", "f": "vers l'intérieur (on y va)", "m": "hors de (on en vient)",
            "t": "sur, à, ou moment", "s": "vers, à qui (destinataire)", "n": "depuis, ou terme d'une comparaison"}
NOMBRE_TXT = {"a": "singulier", "e": "duel", "i": "pluriel", "o": "non comptable", "u": "générique"}
CATEGORIE_ROLE = {"w": "sujet", "l": "objet", "k": "possesseur", "j": "avec", "s": "destinataire"}
PERS_TXT = {"pa": "je", "pe": "nous deux", "pi": "nous (sans toi)", "po": "nous (avec toi)", "ta": "tu",
            "te": "vous deux", "ti": "vous", "sa": "vous (politesse)", "na": "tu (mépris)", "ne": "vous deux (mépris)", "ni": "vous (mépris)", "ke": "eux deux", "ki": "ils",
            "xi": "elles", "ŋi": "ces choses", "ku": "on", "xa": "elle", "ka": "il", "ŋa": "ça"}
VALENCE_TXT = {"ǁa": "causatif (faire faire)", "ǁe": "réciproque (l'un l'autre)"}


def expliquer_verbe(m):
    """Mot verbal analysé -> « kaki = manger · -n : il, elle (3e sg) · -ka : futur »."""
    if isinstance(m, str):
        m = analyser_mot(m)
    if m.get("type") not in ("verbe", "ambigu") or "A" not in m:
        return ""
    morceaux = [f"racine {m['racine']} = « {m['info']['fr']} »"]
    C = m.get("C")
    morceaux.append("-n : 3e personne du singulier" if C is None else f"-{C} : {PERS_TXT.get(C, C)}")
    A, B = m["A"], m["B"]
    if A != "ta":
        tps, ant = A_CONS[A[0]]
        morceaux.append(f"-{A} : {tps}" + (f", {ant} la référence" if ant else "") + f", aspect {ASP[A[1]]}")
    if B != "wa":
        morceaux.append(f"-{B} : {B_CONS[B[0]]}, {MODE[B[1]]}")
    if A == "ta" and B == "wa":
        morceaux.append("trames A et B omises : présent, constaté, réel")
    return " · ".join(morceaux)


def expliquer_mot(m):
    """Un mot de la langue -> (catégorie, explication) pour l'analyse surlignée."""
    t = m["type"]
    if t == "verbe":
        return "verbe", expliquer_verbe(m)
    if t in ("nom", "ambigu", "pronom"):
        role, nb = m.get("role"), m.get("nombre")
        quoi = PRONOMS[m["base"]][3] if t == "pronom" else m["info"]["fr"]
        if not role:
            return "autre", f"pronom « {quoi} »"
        cat = CATEGORIE_ROLE.get(role, "lieu")
        if role == "t" and t != "pronom" and m["info"]["fr"] in NOMS_TEMPS | TEMPS_NUS:
            cat = "temps"
        return cat, f"« {quoi} » + trame -{role}{nb} : {ROLE_TXT.get(role, role)}, {NOMBRE_TXT.get(nb, nb)}"
    if t == "neg":
        return "négation", f"négation « {NEG[m['val']]} » : coup de glotte + ton haut, devant le verbe"
    if t == "phase":
        return "verbe", f"particule de phase : {PHASE[m['val']][0]} {PHASE[m['val']][1]}"
    if t == "valence":
        return "verbe", f"particule de valence : {VALENCE_TXT[m['val']]}"
    if t == "particule":
        return "phrase", f"type de phrase : {PART[m['val']]}"
    if t == "ouvreur":
        return "subordonnée", "ʘ ouvre une proposition enchâssée"
    if t == "propre":
        return "sujet", "ǃ annonce un nom propre (écrit en API)"
    if t == "nombre":
        return "nombre", f"nombre {m['val']} (syllabes voisées)"
    if t == "nue":
        cl = m["info"]["classe"]
        if cl == "qualité":
            return "adverbe", f"« {m['info']['fr']} » sans trame : épithète (avant un nom) ou adverbe (avant un verbe)"
        if est_fermeture(m) or m["racine"] in ("nipa", "pali"):
            return "subordonnée", f"« {m['info']['fr']} » ferme la proposition enchâssée"
        return "autre", f"« {m['info']['fr']} » ({cl})"
    return "autre", glose_mot(m)


def analyse(texte):
    """Phrase dans la langue -> liste de segments {fonction, lc, fr, ex} (un par mot)."""
    out = []
    for m in analyser(texte):
        if m["type"] in ("virgule", "fin"):
            continue
        cat, ex = expliquer_mot(m)
        out.append({"fonction": cat, "lc": [m["raw"]], "fr": [], "ex": ex, "glose": glose_mot(m)})
    return out


# ================================================================ entrée publique
def analyser(texte):
    mots = fusionner_nombres([analyser_mot(t) for t in decouper(texte)])
    return mots


def glose(mots):
    return " ".join(f"{m['raw']}[{glose_mot(m)}]" if m["type"] not in ("virgule", "fin") else m["raw"]
                    for m in mots)


def traduire(texte):
    """Phrase(s) dans la langue -> (français, notes, glose mot à mot)."""
    mots = analyser(texte)
    notes = []
    dans_nom = False
    for m in mots:
        if m["type"] == "propre":
            dans_nom = True
            continue
        if dans_nom:
            if m.get("racine") in CATS:
                dans_nom = False
            continue    # nom propre : prononciation d'origine, pas un mot du lexique
        if m["type"] == "inconnu" or m.get("absent"):
            notes.append(f"mot inconnu : {m['raw']}" + (f" (racine {m['racine']} absente du lexique)"
                                                        if m.get("racine") else ""))
    a = Analyse(mots)
    fr = Francais()
    phrases = []
    while a.i < len(mots):
        debut = a.i
        parts, props = a.phrase()
        if props:
            # topique : « ho X, … »
            if "ho" in parts and len(props) >= 2 and props[0]["verbe"] is None:
                gs = [g for g in grouper(props[0]["items"]) if g["g"] == "np"]
                fr.mentions.update(g["m"]["racine"] for g in gs if g.get("m") and g["m"].get("racine"))
                theme = fr.proposition(props[0])
                reprise = None
                if len(gs) == 1 and gs[0].get("role") == "l":
                    _, _, genre, nb, _ = fr.gn(gs[0])
                    reprise = "les" if nb == "p" else "la" if genre == "f" else "le"
                reste = fr.phrase([x for x in parts if x != "ho"], props[1:], reprise=reprise)
                phrases.append(elider(f"Quant à {theme}, {reste[0].lower()}{reste[1:]}"))
            else:
                phrases.append(fr.phrase(parts, props))
        if a.i == debut:
            a.i += 1
    notes += a.notes + fr.notes
    return " ".join(phrases), notes, glose(mots)


def est_dans_la_langue(texte):
    """Devine le sens : vrai si le texte ressemble plus à la langue construite qu'au français."""
    if re.search(r"[ʘǃǀǁʔŋ]", texte):
        return True
    if re.search(r"[éèêàâîôûçœ]", texte, re.I):
        return False
    mots = [m for m in analyser(texte) if m["type"] not in ("virgule", "fin")]
    if not mots:
        return False
    connus = sum(m["type"] not in ("inconnu",) for m in mots)
    return connus / len(mots) >= 0.6
