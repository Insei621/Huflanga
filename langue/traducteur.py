"""Traducteur français <-> langue construite (v0.1), hors ligne. Le sens est détecté (--fr / --inverse pour forcer).

  python -m langue.traducteur "Mon frère mangera une pomme."   traduit et prononce
  python -m langue.traducteur --muet "..."                       sans le son
  python -m langue.traducteur                                    mode interactif

L'analyse du français vient de spaCy (modèle fr_core_news_lg) : il ne traduit rien, il
étiquette seulement les mots (nature, fonction, temps, personne). La traduction applique
ensuite uniquement les règles de la spécification. Le son vient de Piper, ou d'espeak-ng en secours (synth.py).
"""
import types
import os
import re
import sys

import spacy

ICI = os.path.dirname(os.path.abspath(__file__))
MODELE = "fr_core_news_lg"

# ---------------------------------------------------------------- lexique
try:
    from langue.lexique import norm, racine, chercher, classe, PARTICULES, COMPOSES, RACINES, Voisins, api, NOMS_DE_CATEGORIE
    from langue import conjugaison as CJ, horaires
except ImportError:
    from lexique import norm, racine, chercher, classe, PARTICULES, COMPOSES, RACINES, Voisins, api, NOMS_DE_CATEGORIE
    import conjugaison as CJ
    import horaires

CORREL = {"qui": "potu", "quoi": "pona", "que": "pona", "où": "pomu", "quand": "pola", "comment": "poma",
          "combien": "pomo", "pourquoi": "posi", "ici": "numu", "maintenant": "nula", "ainsi": "numa",
          "là-bas": "mimu", "alors": "mila", "cela": "mina", "ça": "mina", "ceci": "nuna",
          "quelqu'un": "netu", "rien": "kana", "personne": "katu", "toujours": "kela", "partout": "kemu",
          "tout": "kena", "jamais": "kala", "nulle part": "kamu"}
CORREL_NEGATIFS = {"kana", "katu", "kala", "kamu"}
try:
    from langue.conjugaison import ETRE as ETRE_AUX
except ImportError:
    from conjugaison import ETRE as ETRE_AUX
RACINES_TEMPS = {racine(m) for m in ("jour", "nuit", "matin", "soir", "heure", "temps", "semaine", "mois",
                                      "année", "saison") if racine(m)}
FORMES_AVOIR = {"ai", "as", "avons", "avez", "ont", "avais", "avait", "avions", "aviez", "avaient", "aurai",
                "auras", "aura", "aurons", "aurez", "auront"}
MODAUX = {"pouvoir": "wo", "devoir": "wu", "falloir": "wu"}   # -> trame B : possible, obligatoire


# ---------------------------------------------------------------- grilles
DIG = ["da", "ve", "di", "vo", "du", "va", "de", "vi", "do", "vu"]
NOMBRES_FR = {"zéro": 0, "un": 1, "une": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6, "sept": 7,
              "huit": 8, "neuf": 9, "dix": 10, "onze": 11, "douze": 12, "treize": 13, "quatorze": 14,
              "quinze": 15, "seize": 16, "vingt": 20, "trente": 30, "quarante": 40, "cinquante": 50,
              "soixante": 60, "cent": 100, "mille": 1000}
PRONOMS = {  # français -> (pronom, (personne, nombre, genre))
    "je": ("ripa", (1, "s", "m")), "me": ("ripa", (1, "s", "m")), "moi": ("ripa", (1, "s", "m")),
    "tu": ("ruta", (2, "s", "m")), "te": ("ruta", (2, "s", "m")), "toi": ("ruta", (2, "s", "m")),
    "il": ("raka", (3, "s", "m")), "lui": ("raka", (3, "s", "m")), "le": ("raka", (3, "s", "m")),
    "elle": ("rexa", (3, "s", "f")), "la": ("rexa", (3, "s", "f")),
    "nous": ("ripi", (1, "p", "m")), "vous": ("ruti", (2, "p", "m")),
    "ils": ("raki", (3, "p", "m")), "eux": ("raki", (3, "p", "m")), "elles": ("rexi", (3, "p", "f")),
    "les": ("raki", (3, "p", "m")), "leur": ("raki", (3, "p", "m")), "on": ("raku", (3, "g", "m")),
}
POSSESSIFS = {"mon": "ripa", "ma": "ripa", "mes": "ripa", "ton": "ruta", "ta": "ruta", "tes": "ruta",
              "son": "raka", "sa": "raka", "ses": "raka", "notre": "ripi", "nos": "ripi",
              "votre": "ruti", "vos": "ruti", "leur": "raki", "leurs": "raki"}
MOUVEMENT = {"aller", "venir", "arriver", "entrer", "sortir", "partir", "courir", "marcher", "voler",
             "nager", "tomber", "mettre", "jeter", "pousser", "tirer", "donner", "retourner", "rentrer"}
PREP_ROLE = {  # préposition -> (statique, mouvement vers)  ; « de » = provenance
    "dans": ("p", "f"), "en": ("p", "f"), "à": ("t", "s"), "au": ("t", "s"), "aux": ("t", "s"),
    "sur": ("t", "s"), "chez": ("k", "x"), "vers": ("s", "s"), "avec": ("j", "j"),
    "de": ("ŋ", "m"), "du": ("ŋ", "m"), "des": ("ŋ", "m"), "depuis": ("n", "n"), "hors": ("m", "m"),
    "près": ("k", "k"), "dès": ("n", "n"), "par": ("p", "p")}
DATIF_VERBES = {"dire", "donner", "parler", "écrire", "montrer", "demander", "répondre", "envoyer",
                "offrir", "prêter", "raconter", "expliquer", "apprendre", "enseigner", "promettre", "vendre",
                "permettre", "présenter", "rendre", "remercier"}
CLITIQUES = {"me", "te", "lui", "nous", "vous", "leur"}
# prépositions rendues par un mot-outil placé après le nom (postposition)
POSTPOS = {p: racine(p) for p in ("pour", "comme", "à cause de", "sans", "avant", "après", "pendant",
                                  "entre", "contre") if racine(p)}
NEG = {"pas": "ʔa", "point": "ʔa", "plus": "ʔo", "jamais": "ʔu", "encore": "ʔe", "nullement": "ʔi"}
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre",
        "novembre", "décembre"]
# prépositions de lieu rendues par un nom de lieu possédé : « devant la maison » = mami-ka fomi-ta
PREP_LIEU = {"devant": "devant", "derrière": "derrière", "sous": "dessous", "au-dessous": "dessous",
             "dessous": "dessous", "au-dessus": "dessus", "dessus": "dessus", "dehors": "dehors"}
# locutions de lieu en plusieurs mots : spaCy les analyse mal, on les remplace par « devant » le temps
# de l'analyse et on se souvient de la vraie (autour du soleil -> soleil-ka + autour-ta)
LOCUTIONS = {"autour": "autour", "à côté": "côté", "au milieu": "milieu", "en face": "devant", "au bord": "bord"}
LOCUTION_RE = re.compile(r"\b(autour|à côté|au milieu|en face|au bord)\s+(de la |de l'|de l’|du |des |de |d'|d’)", re.I)
ARTICLE_APRES = {"de la ": "la ", "de l'": "l'", "de l’": "l'", "du ": "le ", "des ": "les ", "de ": "", "d'": "", "d’": ""}
AIMER = {"aimer", "adorer", "détester", "préférer", "haïr"}       # « j'aime les pommes » : générique
METEO = {"chaud", "froid", "beau", "doux", "frais", "sec", "humide", "sombre", "clair", "nuit", "jour"}
LIENS_PROP = {"donc": "donc", "mais": "mais", "puis": "puis", "ensuite": "puis"}
# « avoir hâte / envie / besoin / peur de + infinitif » : expressions figées, rendues par un verbe
IDIOMES_AVOIR = {"hâte": ("vouloir", "beaucoup"), "envie": ("vouloir", ""), "besoin": ("devoir", ""),
                 "peur": ("craindre", "")}
IDIOME_RE = re.compile(r"\b(j['’])?([^\W\d_]+) (hâte|envie|besoin|peur) d(?:e\s+|['’])(?=[^\W\d_]+(?:er|ir|re|oir)\b)",
                       re.I)
# « j'ai peur du chien », « j'ai envie d'une pomme » : l'expression suivie d'un nom
IDIOME_NOM_RE = re.compile(r"\b(j['’])?([^\W\d_]+) (hâte|envie|besoin|peur) (du |de la |de l['’]|des |d['’]une |d['’]un )",
                           re.I)
ARTICLE_IDIOME = {"du ": "le ", "de la ": "la ", "de l'": "l'", "de l’": "l'", "des ": "les ", "d'une ": "une ",
                  "d’une ": "une ", "d'un ": "un ", "d’un ": "un "}
PAIRES = {"main", "œil", "pied", "oreille", "jambe", "bras", "genou", "épaule", "aile", "joue", "lèvre", "sein"}
HABITUEL = {"souvent", "habituellement", "généralement", "régulièrement", "fréquemment"}
PARFAIT = {"déjà", "enfin", "récemment"}
# « beaucoup de familles » : le mot de quantité devient une précision devant le nom
QUANTITES = ("beaucoup", "peu", "trop", "assez")
PRONOMS_TONIQUES = ("moi", "toi", "eux")     # spaCy les lit parfois comme des noms (« avec toi »)
# verbe + infinitif -> particule de phase ou de valence (spécification : ǀ phase, ǁa causatif)
PHASES = {"commencer": "ǀa", "mettre": "ǀa", "continuer": "ǀe", "finir": "ǀi", "terminer": "ǀi",
          "achever": "ǀi", "arrêter": "ǀo", "cesser": "ǀo", "recommencer": "ǀu", "faire": "ǁa"}
SANS_PARTITIF = {"parler", "penser", "rêver", "venir", "sortir", "partir", "manquer", "souvenir", "occuper",
                 "servir", "changer", "mourir", "vivre", "rire", "pleurer"}
SUJETS = {"je": 0, "j'": 0, "tu": 1, "il": 2, "elle": 2, "on": 2, "nous": 3, "vous": 4, "ils": 5, "elles": 5}
CLITIQUES_AV = {"ne", "n'", "me", "m'", "te", "t'", "se", "s'", "le", "la", "l'", "les", "lui", "leur", "y",
                "en", "nous", "vous"}
DETERMINANTS = {"le", "la", "les", "l'", "un", "une", "des", "du", "ce", "cet", "cette", "ces", "chaque"}
# mots de secours que spaCy analyse bien, essayés à tour de rôle (« le vent souffle » -> « le vent dort »)
SECOURS_INTRANSITIFS = ("dormir", "parler", "partir", "venir")
SECOURS_TRANSITIFS = ("voir", "regarder", "prendre", "voir")
TEMPS_SIMPLES = ("présent", "imparfait", "futur", "conditionnel", "subjonctif", "passé simple")
TEMPS_MORPH = {"présent": "Mood=Ind|Tense=Pres", "imparfait": "Mood=Ind|Tense=Imp", "futur": "Mood=Ind|Tense=Fut",
               "conditionnel": "Mood=Cnd|Tense=Pres", "subjonctif": "Mood=Sub|Tense=Pres",
               "passé simple": "Mood=Ind|Tense=Past"}


# réponses et exclamations en tête de phrase : (motif, mot français rendu ; None = particule d'exclamation hi)
INTERJECTIONS = {"oui": "oui", "non": "non", "merci beaucoup": "remercier", "merci": "remercier", "bien": "bon",
                 "parfait": "bon", "certainement": "certain", "bonjour": "saluer", "bonsoir": "saluer",
                 "eh bien": None, "eh": None, "ah": None, "oh": None, "hé": None}
INTERJECTION_RE = re.compile(r"^(%s)\b\s*(?:[,.!;:…]+)\s*(.*)$" % "|".join(sorted(INTERJECTIONS, key=len,
                                                                                reverse=True)), re.I)
# « Oui, monsieur. », « Bien, monsieur Fix, dit-il » : la personne à qui l'on parle, entre virgules
INTERPELLATION_RE = re.compile(r"^(.+?),\s*((?i:monsieur|madame|mademoiselle|messieurs|mesdames|mon maître|mon ami)"
                               r"(?:\s+[A-ZÉ][\w-]+)*)\s*((?:,[^.!?…]*)?)([.!?…]*)$")
# « dit-il », « s'écria-t-on » hors question : le sujet repasse devant
INCISE_PRONOM_RE = re.compile(r"\b((?:s['’])?[^\W\d_]+)-(?:t-)?(il|elle|ils|elles|on)\b", re.I)
# « dit simplement Phileas Fogg » -> « Phileas Fogg dit simplement »
INCISE_NOM_RE = re.compile(r"^((?i:dit|répondit|reprit|demanda|répliqua|s['’]écria|ajouta|pensa|murmura|continua))\s+"
                           r"(\w+ment\s+)?((?:(?i:le|la|les|un|une) |(?i:l['’])|[A-ZÉ])[^,.!?;:]*)(.*)$")
# « il ne … que » = seulement, ce n'est pas une négation. Après savoir, croire, dire…, « que » introduit
# au contraire une proposition (« il ne savait que faire », « je ne crois pas »)
RESTRICTION_RE = re.compile(r"\b(?:ne\s+|n['’])((?:(?!(?:pas|plus|jamais|rien|personne|point|aucune?|ni|guère)\b)"
                            r"[^\s,.;:!?'’]+(?:['’]|\s+)){1,5}?)(?:que\s+|qu['’])", re.I)
VERBES_A_QUE = re.compile(r"\b(?:sais|sait|savons|savez|savent|savai\w+|saur\w+|su|dout\w+|croi\w*|croy\w+|pens\w+|"
                          r"dis|dit|disai\w+|dire|veux|veut|voul\w+|ignor\w+|oubli\w+|voi[st]|voyai\w+)\b", re.I)


def restriction(m):
    return m[0] if VERBES_A_QUE.search(m[1]) else f"{m[1]}seulement "


REECRITURES = [(re.compile(motif, re.I), par) for motif, par in (
    # négation et inversion : « N'êtes-vous pas », « Ne pouvait-il » -> le sujet repasse devant
    (r"\b(ne\s+|n['’])([^\W\d_]+)-(?:t-)?(je|tu|il|elle|on|nous|vous|ils|elles)\b", r"\3 \1\2"),
    (r"\b((?:ne\s+|n['’])(?:[^\s,.;:!?]+\s+){0,2}?)point\b(?!\s+(?:de vue|du jour))", r"\1pas"),
    (r"\bce (?=qui\b|que\b|qu['’])", "la chose "),            # « ce qu'il fait »
    (r"\bc['’](?=est\b|était\b|étaient\b)", "cela "),
    (r"\bce (?=n['’]|ne |sont\b|sera\b|serait\b)", "cela "),
    # « il y a » : exister. Pas « il y a deux ans » (= avant), laissé tel quel
    (r"\bil y en a\b", "il existe"),
    (r"\bil (n['’])?y (a|avait|aura|eut)\b(?!\s+(?:\w+\s+(?:ans?|jours?|heures?|mois|semaines?|minutes?)\b|"
     r"longtemps|quelque temps|peu\b))",
     lambda m: f"il {m[1] or ''}" + {"a": "existe", "avait": "existait", "aura": "existera", "eut": "exista"}[m[2].lower()]),
    (r"\b(\d+)\s*(?:heures?|h)\s+(\d+)\b(?!\s*minutes?)", r"\1 heures \2 minutes"),
)]


def lire_nombre(txt):
    return nombre_fr(types.SimpleNamespace(text=txt))


def nom_temps(mot, trame="ta"):
    """« heure » -> ['tome-ta'] ; « lundi » -> ['naki', 'PIti-ta']."""
    parties = chercher(mot) or (chercher("après") + chercher("midi") if mot == "après-midi" else [f"«{mot}»"])
    tete = accentuer(parties[-1]) if len(parties) > 1 else parties[-1]
    return parties[:-1] + [f"{tete}-{trame}"]


def preparer(phrase):
    """Réécrit les tournures que l'analyse perd, sans changer le sens."""
    phrase = RESTRICTION_RE.sub(restriction, phrase.strip())     # avant « il y a », réécrit plus bas
    for motif, par in REECRITURES:
        phrase = motif.sub(par, phrase)
    if not phrase.endswith("?"):
        phrase = INCISE_PRONOM_RE.sub(lambda m: f"{m[2]} {m[1]}", phrase)
    return phrase[:1].upper() + phrase[1:] if phrase else phrase


def morph_verbe(temps, p):
    return f"{TEMPS_MORPH[temps]}|Number={'Sing' if p < 3 else 'Plur'}|Person={p % 3 + 1}|VerbForm=Fin"
_FORMES = {}


def formes():
    """Forme conjuguée -> [(infinitif, temps, personne 0-5)] pour tous les verbes du lexique.

    Sert à reconnaître un verbe quand spaCy se trompe (« le vent souffle » lu comme un adjectif)
    et à retrouver l'infinitif d'un impératif irrégulier (« viens » -> venir).
    """
    if _FORMES:
        return _FORMES
    verbes = ["être", "avoir", "aller", "faire", "pouvoir", "devoir", "vouloir", "venir", "dire", "voir",
              "savoir", "prendre", "mettre"]
    verbes += [i["fr"] for i in RACINES.values() if i["classe"] == "verbe"]
    verbes += [m for m, c in COMPOSES.items() if c["classe"] == "verbe"]
    for v in verbes:
        v = v[3:] if v.startswith("se ") else v[2:] if v.startswith("s'") else v
        if " " in v or not v.endswith(("er", "ir", "re", "oir")):
            continue
        for temps in TEMPS_SIMPLES:
            for p in range(6):
                try:
                    f = CJ.conjuguer(v, temps, p)
                except Exception:
                    continue
                if (v, temps, p) not in _FORMES.get(f, []):
                    _FORMES.setdefault(f, []).append((v, temps, p))
    return _FORMES


def est_infinitif(t):
    """Vrai pour un infinitif, même mal étiqueté par spaCy (« fait rire » : rire/ADJ)."""
    if t.pos_ in ("VERB", "AUX") and "Inf" in t.morph.get("VerbForm"):
        return True
    w = t.text.lower()
    return t.pos_ in ("ADJ", "NOUN", "VERB") and w.endswith(("er", "ir", "re", "oir")) and classe(w) == "verbe"


def decaler(A, sens):
    """Trame A -> même temps, mais « après » ou « avant » la référence (aller / venir de + infinitif)."""
    col = {"p": 0, "f": 0, "m": 0, "t": 1, "s": 1, "n": 1, "k": 2, "x": 2, "ŋ": 2}[A[0]]
    return {"après": "mnŋ", "avant": "fsx"}[sens][col] + "a"


ROLE_TXT = {"w": "sujet", "l": "objet", "j": "avec", "k": "possesseur ou « chez »", "x": "vers chez",
            "ŋ": "de chez", "p": "dans (on y est)", "f": "vers l'intérieur (on y va)", "m": "hors de (on en vient)",
            "t": "sur, à, ou moment", "s": "vers, à qui (destinataire)", "n": "depuis, ou terme d'une comparaison"}
NOMBRE_TXT = {"a": "singulier", "e": "duel", "i": "pluriel", "o": "non comptable", "u": "générique"}
CATEGORIE_ROLE = {"w": "sujet", "l": "objet", "k": "possesseur", "j": "avec", "s": "destinataire"}
TEMPS_FR = {"jour", "nuit", "matin", "soir", "heure", "temps", "semaine", "mois", "année", "an", "saison", "aube",
            "midi", "minuit", "été", "hiver", "printemps", "automne", "demain", "hier", "aujourd'hui", "moment"}
SUBORDONNEES = {"si": "condition « si » : aucun mot, le verbe prend le mode hypothétique -we (trame B)",
                "quand": "temps « quand » : ʘ + proposition + nipa-ta (« au temps où »)",
                "parce": "cause « parce que » : ʘ + proposition + malu, la cause en premier",
                "sans": "« sans » : ʘ + proposition + loke",
                "pour": "but « pour » : ʘ + proposition + miki, placé après comme une postposition",
                "que": "« que » : ʘ + proposition + pali-la (« la chose que… »)"}


UN_PEU = re.compile(r"\bun peu\b(?!\s+(?:de\b|d['’]))", re.I)
INVERSION = re.compile(r"\b([^\W\d_]+)-(?:t-)?(je|tu|il|elle|on|nous|vous|ils|elles)\b", re.I)


ELISIONS = {"j": "je", "m": "me", "t": "te", "l": "le", "s": "se", "qu": "que", "d": "de", "n": "ne"}


def quantifie(t):
    """Le nom compté dans « beaucoup de X », ou None."""
    if t is None or t.text.lower() not in QUANTITES:
        return None
    return next((c for c in t.children if c.dep_ in ("nmod", "obl:mod", "obl:arg", "obl")
                 and any(x.text.lower() in ("de", "d'", "d’", "des") for x in c.children)), None)


def cle(t):
    """Forme normalisée d'un mot (gère j', m', l'...)."""
    w = t.text.lower().replace("’", "'").rstrip("'")
    return ELISIONS.get(w, w)


def categorie_nommee(t):
    categorie = NOMS_DE_CATEGORIE.get(t.lemma_.lower())
    if t.pos_ == "NOUN" or (categorie == "ŋepa" and t.dep_ in ("obj", "xcomp", "advmod")
                            and t.head.lemma_ in ("parler", "comprendre", "apprendre")):
        return categorie
    return None


def nombre_fr(t):
    s = t.text.lower().replace(" ", "")
    if re.fullmatch(r"\d+", s):
        return int(s)
    parts = re.split(r"[-\s]", t.text.lower())
    if all(p in NOMBRES_FR or p == "et" for p in parts):
        total, cur = 0, 0
        for p in parts:
            if p == "et":
                continue
            v = NOMBRES_FR[p]
            if v == 100:
                cur = (cur or 1) * 100
            elif v == 1000:
                total += (cur or 1) * 1000
                cur = 0
            else:
                cur += v
        return total + cur
    return None


def nombre_lc(t):
    """Jeton français -> nombre dans la langue (texte), ou None.

    0,3 -> vo be ga (trois dixièmes) ; 0,427 -> du-ge di-ga vi be gi ; 3,14 -> vo bi ve du (virgule) ;
    -3 -> be vo ; 1/2 -> ve bo di (sur).
    """
    s = t.text.replace(" ", "").replace("\u2212", "-") if hasattr(t, "text") else str(t)
    neg = s.startswith("-")
    s = s.lstrip("-+")
    pre = "be " if neg else ""
    m = re.fullmatch(r"(\d+)/(\d+)", s)
    if m:
        return pre + nombre_puissances(int(m.group(1))) + " bo " + nombre_puissances(int(m.group(2)))
    m = re.fullmatch(r"(\d+)[,.](\d+)", s)
    if m:
        entier, dec = m.group(1), m.group(2)
        if int(entier) == 0 and len(dec) <= 3:      # 0,3 = trois dixièmes : be + puissance
            return pre + nombre_puissances(int(dec)) + " be " + ["ga", "ge", "gi"][len(dec) - 1]
        return pre + " ".join([nombre_puissances(int(entier)), "bi"] + [DIG[int(c)] for c in dec])
    n = nombre_fr(t) if hasattr(t, "text") else None
    if n is None and re.fullmatch(r"\d+", s):
        n = int(s)
    return pre + nombre_puissances(n) if n is not None else None


def nombre_puissances(n):
    if n == 0:
        return DIG[0]
    out = []
    for v, w in ((10**9, "gu"), (10**6, "go"), (1000, "gi")):
        if n >= v:
            out += _sous_mille(n // v) + [w]
            n %= v
    return " ".join(out + _sous_mille(n))


def _sous_mille(n):
    out = []
    h, t, u = n // 100, n % 100 // 10, n % 10
    if h:
        out.append(DIG[h] + "-ge")
    if t:
        out.append(DIG[t] + "-ga")
    if u:
        out.append(DIG[u])
    return out


def accentuer(mot):
    """Met en majuscules la 1re syllabe (CV) : accent après épithète ou relative."""
    if mot.startswith(("ǃ", "ʘ")) or not mot:
        return mot
    return mot[:2].upper() + mot[2:]


# ---------------------------------------------------------------- traduction
class Traducteur:
    def __init__(self):
        for m in (MODELE, "fr_core_news_md", "fr_core_news_sm"):
            try:
                self.nlp = spacy.load(m)
                self.modele = m
                break
            except OSError:
                continue
        else:
            raise SystemExit("Aucun modèle français spaCy. Lance : python -m spacy download fr_core_news_lg")
        self.voisins = Voisins(self.nlp)
        self.noms = {}       # indice de jeton -> nom propre remplacé par « il » pour l'analyse
        self.topique = None  # objet d'un passif mis en topique (ho) par la proposition principale
        self.segments = []   # analyse surlignée : fonction, mots français, mots de la langue, explication
        self.originaux = {}  # mot de la phrase réécrite -> mot tapé (impératif : manger -> Mange)
        self.locutions = []  # pour chaque « devant » de la phrase analysée : la vraie locution, ou None
        self.substituts = {} # indice de jeton -> mot tapé, quand spaCy a analysé un mot de remplacement
        self.un_peu = False  # la phrase disait « un peu » (réécrit « peu » pour l'analyse)
        self.nlp.tokenizer.add_special_case("grands-parents", [{"ORTH": "grands-parents"}])

    # ---- analyse surlignée
    def texte_original(self, t):
        if t.i in self.noms:
            v = self.noms[t.i]
            return " ".join(v) if isinstance(v, list) else v
        if t.i in self.substituts:
            return self.substituts[t.i]
        return self.originaux.get(t.text.lower(), t.text)

    def noter(self, fonction, toks, lc, ex=""):
        """Relève une fonction de la phrase pour l'interface (aucun effet sur la traduction)."""
        fr = [(t.i, self.texte_original(t)) if not isinstance(t, str) else (10**6, t) for t in toks]
        fr = [x for x in sorted(set(fr)) if x[1].strip(".,;:")]
        lc = [w for w in lc if w and w not in (",",)]
        if fr or lc:
            self.segments.append({"fonction": fonction, "fr": [x[1] for x in fr], "lc": lc, "ex": ex,
                                  "_i": {x[0] for x in fr}})

    def analyse(self):
        """Segments de la dernière traduction (français -> langue), prêts pour le JSON."""
        def ordre(s):
            if s["fonction"] == "phrase":
                return -1
            return min(s["_i"]) if s["_i"] else 10**7
        segs = sorted(self.segments, key=ordre)
        return [{k: v for k, v in s.items() if not k.startswith("_")} for s in segs]

    # ---- analyse : spaCy, puis réparation de ses erreurs connues
    def analyser(self, texte):
        self.noms = {}
        self.substituts = {}
        doc0 = self.nlp(texte)
        for essai in range(len(SECOURS_INTRANSITIFS)):
            self.noms, self.substituts = {}, {}
            doc = self.reanalyser(doc0, essai)
            mal = [t for t in doc if t.i in self.substituts and t.dep_ in ("acl", "amod", "nmod", "flat:name", "appos")]
            if not mal:
                break             # le mot de secours est bien lu comme un verbe ; sinon on essaie le suivant
        return self.corriger_lemmes(doc)

    def reanalyser(self, doc, essai):
        """Applique les réparations (essai = quel mot de secours) et réanalyse ; renvoie le doc."""
        subs = self.reparations(doc, essai)
        if subs:
            toks, out, cibles, k, origine = list(doc), "", {}, 0, {}
            while k < len(toks):
                if k in subs:
                    rempl, n, info = subs[k]
                    cibles[len(out)] = info
                    origine[len(out)] = toks[k].text
                    out += rempl + toks[k + n - 1].whitespace_
                    k += n
                else:
                    out += toks[k].text_with_ws
                    k += 1
            doc = self.nlp(out)
            for t in doc:
                if t.idx in cibles:
                    sorte, val = cibles[t.idx]
                    if sorte == "nom":
                        self.noms[t.i] = val
                    else:
                        self.substituts[t.i] = origine[t.idx]
                        t.lemma_ = val[0]
                        t.pos_ = "VERB"
                        t.set_morph(val[1])
        return self.corriger_lemmes(doc)

    def reparations(self, doc, essai=0):
        """Repère ce que spaCy analyse mal et propose une phrase de remplacement à réanalyser.

        - un nom propre sujet (« Pierre mange et Marie boit ») : spaCy le soude au verbe
          (flat:name) ; on le remplace par « il » / « elle » le temps de l'analyse ;
        - une forme verbale après un sujet, mais lue comme nom ou adjectif (« le vent souffle »,
          « tu manges ») : on la remplace par la même forme d'un verbe que spaCy connaît bien
          (voir, ou dormir s'il n'y a pas d'objet), puis on remet le vrai lemme.
        """
        F = formes()
        toks = list(doc)
        subs, noms = {}, set()

        def bas(t):
            return t.text.lower().replace("’", "'")

        def apres_clitiques(k):
            while k < len(toks) and bas(toks[k]) in CLITIQUES_AV:
                k += 1
            return toks[k] if k < len(toks) else None

        k = 0
        while k < len(toks):
            t = toks[k]
            w = bas(t)
            prev = toks[k - 1] if k else None
            debut = prev is None or prev.text in ".!?"
            if t.text[:1].isupper() and t.text.replace("-", "").isalpha() and w not in SUJETS \
                    and (w not in F or not debut) and w not in DETERMINANTS and w not in POSSESSIFS and w not in CORREL \
                    and (t.pos_ == "PROPN" or not debut) \
                    and (prev is None or prev.pos_ in ("PUNCT", "CCONJ", "ADV", "SCONJ")):
                def nom_jusqua(a):
                    b = a + 1
                    while b < len(toks) and toks[b].text[:1].isupper() and toks[b].text.isalpha() \
                            and bas(toks[b]) not in F:
                        b += 1
                    return b
                j = nom_jusqua(k)
                liste = [" ".join(x.text for x in toks[k:j])]
                while j + 1 < len(toks) and bas(toks[j]) in ("et", "ou") and toks[j + 1].text[:1].isupper() \
                        and toks[j + 1].text.isalpha():
                    j2 = nom_jusqua(j + 1)
                    liste.append(" ".join(x.text for x in toks[j + 1:j2]))
                    j = j2
                suite = apres_clitiques(j)
                if suite is not None and bas(suite) in F:
                    if len(liste) > 1:
                        pro, val = "ils", liste
                    else:
                        pro, val = ("elle" if "Fem" in t.morph.get("Gender") else "il"), liste[0]
                    subs[k] = (pro.capitalize() if debut else pro, j - k, ("nom", val))
                    noms.add(k)
                    k = j
                    continue
            # (dernier cas : spaCy coupe la phrase juste avant le verbe, « Mes amis | ont trois chats »)
            coupe = t.is_sent_start and prev is not None and prev.text not in ".!?;:"
            if w in F and (t.pos_ not in ("VERB", "AUX") or coupe
                           or t.dep_ in ("amod", "acl", "flat:name", "nmod", "appos")) \
                    and prev is not None and (prev.pos_ not in ("DET", "ADP") or bas(prev) in SUJETS
                                              or (bas(prev) in CLITIQUES_AV and k > 1 and bas(toks[k - 2]) in SUJETS)):
                j = k - 1
                while j > 0 and bas(toks[j]) in CLITIQUES_AV and bas(toks[j]) not in SUJETS \
                        and (toks[j].pos_ != "DET" or bas(toks[j - 1]) in SUJETS):
                    j -= 1
                s = toks[j]
                if bas(s) in SUJETS or s.pos_ in ("NOUN", "PROPN") or j in noms:
                    if bas(s) in SUJETS:
                        p = SUJETS[bas(s)]
                    else:
                        p = 5 if "Plur" in s.morph.get("Number") else 2
                    cands = F[w]
                    inf, temps, p = next((c for c in cands if c[2] == p), cands[0])
                    nxt = toks[k + 1] if k + 1 < len(toks) else None
                    transitif = (nxt is not None and (nxt.pos_ in ("DET", "NOUN", "PROPN", "NUM")
                                                      or bas(nxt) in POSSESSIFS))                         or bas(prev) in ("l'", "le", "la", "les")
                    # au présent : spaCy le connaît mieux ; le vrai temps est remis par set_morph
                    secours = SECOURS_TRANSITIFS if transitif else SECOURS_INTRANSITIFS
                    choix = [x for x in secours if CJ.conjuguer(x, "présent", p) != w]
                    rempl = CJ.conjuguer(choix[essai % len(choix)], "présent", p)
                    subs[k] = (rempl.capitalize() if t.text[:1].isupper() else rempl, 1,
                               ("verbe", (inf, morph_verbe(temps, p))))
            # « j'irai voir » : spaCy fait du verbe conjugué un dépendant de l'infinitif ; on analyse
            # « je vais voir », puis on remet le vrai temps
            elif w in F and t.dep_ in ("dep", "aux") and "Inf" in t.head.morph.get("VerbForm") and t.head.i > t.i \
                    and t.pos_ in ("VERB", "AUX"):
                inf, temps, p = F[w][0]
                if temps != "présent":
                    rempl = CJ.conjuguer(inf, "présent", p)
                    subs[k] = (rempl, 1, ("verbe", (inf, morph_verbe(temps, p))))
            k += 1
        return subs

    # ---- lexique : racine simple, composé, ou mot de sens proche
    def parties(self, t_ou_lemme, notes, approx=True):
        """Renvoie (modifieurs, tête, particules) pour un mot français, ou None.

        Cherche le lemme puis la forme écrite, dans les racines puis les composés ;
        en dernier recours, le mot du lexique le plus proche par le sens (signalé dans les notes).
        """
        if isinstance(t_ou_lemme, str):
            essais = [t_ou_lemme]
        else:
            essais = [t_ou_lemme.lemma_, t_ou_lemme.text]
        p = next((chercher(e) for e in essais if chercher(e)), None)
        if not p and approx:
            for e in essais:
                v = self.voisins.proche(e)
                if v:
                    notes.append(f"« {e} » absent du lexique : rendu par « {v[0]} » (sens proche)")
                    p = chercher(v[0])
                    break
        if not p:
            return None
        racines = [x for x in p if x not in PARTICULES]
        return racines[:-1], racines[-1], [x for x in p if x in PARTICULES]

    @staticmethod
    def classe_compose(t):
        for e in (t.lemma_, t.text):
            c = COMPOSES.get(norm(e))
            if c:
                return c["classe"]
        return None

    # ---- personne -> trame C
    @staticmethod
    def trame_c(pers):
        p, n, g = pers
        if p == 1:
            return {"s": "pa", "p": "pi"}.get(n, "pi")
        if p == 2:
            return {"s": "ta", "p": "ti"}.get(n, "ti")
        if n == "s":
            return None  # -n
        if n == "g":
            return "ku"
        return {"m": "ki", "f": "xi", "n": "ŋi"}[g]

    def personne(self, verbe, sujet):
        sujet = quantifie(sujet) or sujet
        if sujet is not None:
            if cle(sujet) in PRONOMS:
                return PRONOMS[cle(sujet)][1]
            n = "p" if "Plur" in sujet.morph.get("Number") else "s"
            g = "f" if "Fem" in sujet.morph.get("Gender") else "m"
            return (3, n, g)
        m = verbe.morph
        p = int((m.get("Person") or ["3"])[0])
        n = "p" if "Plur" in m.get("Number") else "s"
        return (p, n, "m")

    @staticmethod
    def categorie(t, role):
        """Mot de catégorie d'un nom propre : personne (lama), ville (lomu) ou pays (nuka)."""
        cas = next((c.text.lower() for c in t.children if c.dep_ == "case"), "")
        # « rentrer à l'Hermite » : après un verbe de mouvement, « à X » est un lieu, pas une personne
        vers_lieu = role in "sfm" and t.head.lemma_ in MOUVEMENT and cas in ("à", "au", "en", "dans", "de", "du")
        lieu = t.ent_type_ in ("LOC", "GPE") or role in "pfmtn" or vers_lieu
        if (t.ent_type_ == "PER" and not vers_lieu) or not lieu or (role in "wljkxŋ" and not vers_lieu):
            return "lama"
        return "lomu" if cas == "à" else "nuka"

    # ---- groupe nominal
    def groupe_nominal(self, t, role, notes, accent_tete=False, nombre_force=None):
        """Renvoie la liste de mots (dans l'ordre) pour le nom t avec la consonne de rôle.

        Relève aussi le groupe pour l'analyse surlignée : ses mots propres (le nom, ses
        déterminants, épithètes, préposition) et ce qu'ils deviennent, moins les groupes
        imbriqués (possesseur, relative) qui sont relevés à part.
        """
        compte = quantifie(t)
        if compte is not None:
            quantite = racine(t.text.lower())
            nombre = None if "Plur" in compte.morph.get("Number") else "o"
            self.noter(CATEGORIE_ROLE.get(role, "lieu"), [t], [quantite], "quantité : précision devant le nom")
            return [quantite] + self.groupe_nominal(compte, role, notes, True, nombre)
        n0 = len(self.segments)
        res = self._groupe_nominal(t, role, notes, accent_tete, nombre_force)
        imbriques = self.segments[n0:]
        deja = set().union(*[s["_i"] for s in imbriques]) if imbriques else set()
        lc = list(res)
        for s in imbriques:
            for w in s["lc"]:
                if w in lc:
                    lc.remove(w)
        lc = [w for w in lc if w != "tapi"]
        # mots propres du groupe : sans les coordonnés, relatives et compléments (relevés à part)
        a_part = [c for c in t.children if c.dep_ in ("conj", "acl:relcl", "acl", "nmod")]
        hors = {x.i for c in a_part for x in c.subtree}
        toks = [x for x in t.subtree if x.i not in deja and x.i not in hors and x.dep_ not in ("punct", "cc")]
        nb = next((re.match(rf".*-{role}([aeiou])$", w.lower()).group(1) for w in res
                   if re.match(rf".*-{role}([aeiou])$", w.lower())), "")
        nom_seul = "ǃ" in res and (t.i in self.noms or t.pos_ == "PROPN" or categorie_nommee(t))
        if nom_seul:
            ex = "nom propre : clic ǃ, le nom en API, puis un mot de catégorie qui porte la trame et l'accent"
        elif t.pos_ == "PRON" and cle(t) in CORREL:
            ex = "mot du tableau croisé (qui, quoi, où, rien…) + trame"
        elif t.pos_ == "PRON":
            ex = "pronom r- + trame" + (" (facultatif comme sujet : le verbe porte déjà la personne)"
                                        if role == "w" else "")
        else:
            ex = "nom + trame"
            if any(c.dep_ in ("flat:name", "appos") and c.pos_ == "PROPN" for c in t.children):
                ex += " · nom propre en apposition : ǃ + nom en API + lama"
        if nb:
            ex += f" · -{role}{nb} : {ROLE_TXT.get(role, role)}, {NOMBRE_TXT.get(nb, nb)}"
        if not nom_seul and any(w[:2].isupper() and lc[max(i - 2, 0)] != "ǃ"
                                for i, w in enumerate(lc) if i and w[:1].isalpha()):
            ex += " · accent sur le mot qui suit une épithète"
        self.noter(CATEGORIE_ROLE.get(role, "lieu") if not (role == "t" and nb and t.lemma_ in TEMPS_FR) else "temps",
                   toks, lc, ex)
        return res

    def _groupe_nominal(self, t, role, notes, accent_tete=False, nombre_force=None):
        nombre = nombre_force or ("i" if "Plur" in t.morph.get("Number") else "a")
        if any(d.dep_ == "det" and d.text.lower() in ("du", "de la", "de l'") for d in t.children):
            nombre = "o"   # partitif : non comptable
        if nombre == "i" and not nombre_force and t.lemma_ in PAIRES \
                and not any(d.dep_ == "nummod" for d in t.children):
            nombre = "e"   # les deux mains, les yeux : duel
        possesseur, chiffre, epithetes, relatives = [], [], [], []
        superlatif = False
        for d in t.children:
            dl = d.text.lower()
            if d.dep_ == "det":
                if dl in POSSESSIFS:
                    possesseur = [POSSESSIFS[dl] + "-ka"]
                elif dl in ("un", "une"):
                    chiffre = [DIG[1]]
                if dl in ("le", "la", "les", "l'") and any(c.text.lower() == "plus" for a in t.children
                                                            if a.dep_ == "amod" for c in a.children):
                    superlatif = True
            elif d.dep_ == "nummod":
                n = nombre_fr(d)
                lc_n = nombre_lc(d)
                defini = any(x.dep_ == "det" and x.text.lower() in ("les", "ces", "mes", "tes", "ses", "nos", "vos",
                                                                    "leurs") for x in t.children)
                if n == 2 and defini and not nombre_force:
                    nombre = "e"       # « les deux fruits » : la paire connue, le duel (tiju-le)
                elif lc_n is not None:
                    chiffre = [lc_n]
            elif d.dep_ == "amod":
                p = self.parties(d, notes)
                if p:
                    epithetes.append(" ".join(p[0] + [p[1]]) + (" " + DIG[1] if superlatif else ""))
                else:
                    notes.append(f"adjectif inconnu : {d.text}")
                    epithetes.append(f"«{d.text}»")
            elif d.dep_ in ("nmod",) and any(c.dep_ == "case" and c.text.lower() in ("de", "du", "des", "d'")
                                             for c in d.children):
                possesseur = self.groupe_nominal(d, "k", notes)
            elif d.dep_ == "acl:relcl":
                relatives.append(self.proposition(d, notes, relative=True))
                pro = [x for x in d.children if x.lemma_ in ("qui", "que", "dont", "où", "lequel")]
                self.noter("subordonnée", pro, ["ʘ"],
                           "relative : traitée comme une grande épithète, avant le nom, ouverte par ʘ ; "
                           "le mot qui suit est accentué")
        # tête
        categorie_empruntee = categorie_nommee(t)
        if t.lemma_.lower().rstrip("s") in horaires.JOURS or t.text.lower().rstrip("s") in horaires.JOURS:
            jour = next(j for j in horaires.JOURS if j in (t.lemma_.lower().rstrip("s"), t.text.lower().rstrip("s")))
            return epithetes + nom_temps(jour, role + nombre)
        if categorie_empruntee or t.i in self.noms or (t.pos_ == "PROPN" and t.text[:1].isupper()
                                and not (t.i == t.sent.start and chercher(t.text))):
            val = t.lemma_ if categorie_empruntee else self.noms.get(t.i) or " ".join(
                [t.text] + [c.text for c in t.children if c.dep_ == "flat:name"])
            liste = val if isinstance(val, list) else [val]
            nb_nom = "a" if isinstance(val, list) else nombre
            categorie = categorie_empruntee or self.categorie(t, role)
            tete = []
            for n_i, nom in enumerate(liste):     # plusieurs noms remplacés par « ils » : X tapi Y
                tete += (["tapi"] if n_i else []) + ["ǃ", api(nom),
                                                     accentuer(categorie + "-" + role + nb_nom)]
            suite = []
            for cj in t.children:     # « Pierre et Marie »
                if cj.dep_ == "conj" and cj.pos_ in ("NOUN", "PROPN", "PRON"):
                    suite += ["tapi"] + self.groupe_nominal(cj, role, notes)
            return possesseur + epithetes + chiffre + tete + suite
        if t.pos_ == "NUM":
            lc_n = nombre_lc(t)
            return [lc_n] if lc_n is not None else [f"«{t.text}»"]
        mot = cle(t)
        mods = []          # racines d'un composé, placées juste avant la tête
        pronom_objet = t.dep_ in ("obj", "iobj") and mot in ("le", "la", "les", "lui")   # « je l'espère »
        if t.pos_ == "PRON" or mot in PRONOMS_TONIQUES or pronom_objet:
            if mot == "y":                        # « j'y vais » : là-bas
                tete = CORREL["là-bas"]
            elif mot == "en":                     # « il en parle » : de cela
                tete, role = CORREL["cela"], "ŋ"
            elif mot in PRONOMS:
                tete = PRONOMS[mot][0]
            elif mot in CORREL:
                tete = CORREL[mot]
            else:
                notes.append(f"pronom non traduit : {t.text}")
                tete = f"«{t.text}»"
        else:
            p = self.parties(t, notes, approx=False)
            if mot in ("personne", "rien") and not any(d.dep_ == "det" for d in t.children):
                p = None
            if not p and mot in CORREL:
                tete = CORREL[mot]
            else:
                p = p or self.parties(t, notes)
                if p:
                    mods, tete = p[0], p[1]
                else:
                    notes.append(f"mot absent du lexique : {t.lemma_}")
                    tete = f"«{t.lemma_}»"
        tete_mot = f"{tete}-{role}{nombre}"
        appos = [c for c in t.children if c.dep_ in ("flat:name", "appos") and c.pos_ == "PROPN"]
        if appos:
            suite = ["ǃ", api(" ".join(a.text for a in appos)), accentuer(f"lama-{role}{nombre}")]
        else:
            suite = []
        # accent sur le mot qui suit une épithète ou une relative (et sur la tête d'un composé)
        avant = possesseur + [w for r in relatives for w in ["ʘ"] + r] + epithetes
        if epithetes or relatives:
            if chiffre:
                chiffre = [accentuer(chiffre[0])] + chiffre[1:]
            elif mods:
                mods = [accentuer(mods[0])] + mods[1:]
        if mods or ((epithetes or relatives) and not chiffre) or accent_tete:
            tete_mot = accentuer(tete_mot)
        for cj in t.children:     # « trois sœurs et deux frères »
            if cj.dep_ == "conj" and cj.pos_ in ("NOUN", "PROPN", "PRON"):
                suite += ["tapi"] + self.groupe_nominal(cj, role, notes)
        return avant + chiffre + mods + [tete_mot] + suite

    # ---- verbe et sa trame
    def forme_verbale(self, v, pers, notes, lemme=None, mode_force=None, temps_force=None, aspect=None,
                      parfait=False, decalage=None):
        """Renvoie (modifieurs, verbe, particules) : v donne le temps, lemme le sens (défaut : v).

        aspect : voyelle imposée (u = habituel, « souvent ») ; parfait : passé composé à valeur
        de résultat (« déjà ») rendu par sa ; decalage : « après » (aller + inf.) ou « avant »
        (venir de + inf.) la référence.
        """
        auxs = [c for c in v.children if c.dep_ in ("aux:tense", "aux:pass", "aux", "cop")]
        texte_v = self.texte_original(v).lower()
        # trame A
        A = "ta"
        tense = v.morph.get("Tense")
        mood = v.morph.get("Mood")
        aux_t = auxs[0].morph.get("Tense") if auxs else []
        aux_mood = auxs[0].morph.get("Mood") if auxs else []
        part_passe = "Part" in v.morph.get("VerbForm") and "Past" in tense
        # passé simple reconnu à sa forme (spaCy le lit souvent comme un présent) : il mangea, ils partirent
        temps_ecrits = {x[1] for x in formes().get(texte_v, [])}
        passe_simple = temps_ecrits == {"passé simple"}
        temps_indic = temps_ecrits - ({"subjonctif"} if "Sub" not in mood else set())   # « parles » : présent ou subj.
        # futur reconnu à sa terminaison, sauf si la table des formes dit autre chose
        # (« nous mesurons » est un présent, « il pleura » un passé simple)
        futur_suffixe = re.search(r"(rai|ras|ra|rons|rez|ront)$", texte_v) and not re.search(r"(rais|rait)$", texte_v)             and not passe_simple and (not temps_ecrits or "futur" in temps_ecrits)
        cond_suffixe = re.search(r"(rais|rait|rions|riez|raient)$", texte_v)
        if any(a.dep_ == "aux:tense" or (a.dep_ == "aux:pass" and (lemme or v.lemma_) in ETRE_AUX)
               for a in auxs) and part_passe:
            if "Imp" in aux_t:
                A = "fo"              # plus-que-parfait
            elif "Fut" in aux_t:
                A = "xo"              # futur antérieur
            else:
                # passé composé : récit -> passé perfectif ; « déjà », « jamais » -> présent accompli
                A = "sa" if parfait else "pi"
        elif passe_simple:
            A = "pi"                  # passé simple -> passé perfectif
        elif len(temps_indic) == 1 and not auxs and temps_indic <= {"présent", "imparfait", "futur", "conditionnel"}:
            # « tu parles » : spaCy y voit parfois un futur ; la forme dit présent
            A = {"présent": "ta", "imparfait": "pe", "futur": "ka", "conditionnel": "ma"}[next(iter(temps_indic))]
        elif "Fut" in tense or (futur_suffixe and "Ind" in mood and v.lemma_.endswith(("r", "re"))):
            A = "ka"
        elif cond_suffixe or "Cnd" in mood:
            A = "ma"                  # futur dans le passé
        elif "Imp" in tense:
            A = "pe"                  # imparfait -> passé en cours
        elif "Past" in tense and "Fin" in v.morph.get("VerbForm"):
            A = "pi"                  # passé simple
        if decalage:
            A = decaler(A, decalage)
        if aspect and A[1] in "aie":
            A = ("p" if A == "pi" else A[0]) + aspect     # « il mangeait souvent » -> pu
        if temps_force:
            A = temps_force
        # trame B
        B = "wa"
        if "Sub" in mood:
            B = "wi"
        if mode_force:
            B = mode_force
        p = self.parties(lemme if lemme else v, notes)
        if p:
            mods, racine_v, parts = p
        else:
            mods, racine_v, parts = [], f"«{lemme or v.lemma_}»", []
            notes.append(f"verbe absent du lexique : {lemme or v.lemma_}")
        c = self.trame_c(pers)
        mot = racine_v + ("n" if c is None else "-" + c)
        if A != "ta":
            mot += "-" + A
        if B != "wa":
            mot += "-" + B
        return mods, mot, parts

    # ---- proposition
    def proposition(self, v, notes, relative=False, mode_force=None, temps_force=None, imperatif=False,
                    pers_herite=None, exclure=(), neg_herite=None, principale=False):
        """Traduit la proposition dont v est la tête. Renvoie une liste de mots."""
        enfants = [c for c in v.children if c not in exclure]
        lemme_v = v.lemma_
        # pouvoir / devoir / falloir + infinitif -> le mode de la trame B sur l'infinitif
        modal = None
        if v.lemma_ in MODAUX:
            x = next((c for c in enfants if c.dep_ == "xcomp" and c.pos_ in ("VERB", "AUX")), None)
            if x is not None:
                modal = MODAUX[v.lemma_]
                enfants = [c for c in enfants if c is not x] + list(x.children)
                lemme_v = x.lemma_
        # aller / venir de / commencer à / faire + infinitif : le verbe porte le temps, l'infinitif le sens
        decalage, particules_v = None, []
        if modal is None and (v.lemma_ in PHASES or v.lemma_ in ("aller", "venir")):
            x = next((c for c in enfants if c.dep_ in ("xcomp", "ccomp", "obj", "advcl") and est_infinitif(c)), None)
            if x is not None:
                marque = next((m.text.lower() for m in x.children if m.dep_ in ("mark", "case")), "")
                se = any(cle(c) == "se" for c in enfants)
                lieu = any(c.dep_.startswith("obl") for c in enfants)
                if v.lemma_ == "aller" and not lieu and marque not in ("pour",) \
                        and (v.morph.get("Tense") in (["Pres"], ["Imp"])) and not self.futur_ecrit(v):
                    decalage = "après"                 # je vais manger : futur proche
                elif v.lemma_ == "venir" and marque in ("de", "d'"):
                    decalage = "avant"                 # je viens de manger : passé récent
                elif v.lemma_ in PHASES and (v.lemma_ != "mettre" or se) and (v.lemma_ != "faire" or not marque):
                    particules_v = [PHASES[v.lemma_]]
                if decalage or particules_v:
                    enfants = [c for c in enfants if c is not x and not (v.lemma_ == "mettre" and cle(c) == "se")] \
                        + [c for c in x.children if c.dep_ not in ("mark",)]
                    lemme_v = x.lemma_ if "Inf" in x.morph.get("VerbForm") else x.text.lower()
        # « ça m'a fait pleurer » : spaCy fait parfois de « fait » un simple dépendant de l'infinitif
        v_temps = v
        faire = next((c for c in enfants if c.lemma_ == "faire" and c.dep_ in ("dep", "aux", "aux:caus")
                      and "Inf" in v.morph.get("VerbForm")), None)
        if faire is not None and not particules_v:
            particules_v = ["ǁa"]
            v_temps = faire
            enfants = [c for c in enfants if c is not faire] + [c for c in faire.children if c.dep_ != "punct"]
        if lemme_v == "devenir":
            x = next((c for c in enfants if c.dep_ in ("xcomp", "obj", "advmod") and classe(c.lemma_) == "qualité"),
                     None)
            if x is not None:
                lemme_v, particules_v = x.lemma_, ["ǀa"]
                enfants = [c for c in enfants if c is not x]
        if not chercher(lemme_v):
            pronom = next((c for c in enfants if cle(c) in ("se", "me", "te", "nous", "vous")
                           and c.dep_ in ("expl:comp", "expl:pv", "obj", "iobj")), None)
            if pronom is not None and norm(f"se {lemme_v}") in COMPOSES:
                lemme_v = f"se {lemme_v}"
                enfants = [c for c in enfants if c is not pronom]
        aspect, parfait = None, False
        sujet = next((c for c in enfants if c.dep_ in ("nsubj", "nsubj:pass", "expl:subj")), None)
        if sujet is None:      # « Ça m'a fait pleurer » : sujet étiqueté dep
            sujet = next((c for c in enfants if c.dep_ == "dep" and c.pos_ == "PRON" and c.i < v.i
                          and cle(c) in ("ça", "cela", "ceci", "il", "elle", "on", "ils", "elles")), None)
        # passif : pas de passif dans la langue ; l'agent devient sujet, sinon « on » (trame ku)
        passif = any(c.dep_ in ("aux:pass", "nsubj:pass") for c in enfants) and lemme_v not in ETRE_AUX \
            and "Part" in v.morph.get("VerbForm") and classe(lemme_v) == "verbe"
        patient = None
        if passif:
            patient = sujet
            sujet = next((c for c in enfants if c.dep_ == "obl:agent"), None)
        objets, lieux, temps_, neg, apres, adverbes = [], [], [], [], [], []
        neg_toks = []
        sub_avant = []
        neg_ne = False
        # copule : « X est grand » -> la qualité devient le verbe
        cop = next((c for c in enfants if c.dep_ == "cop"), None)
        pers = self.personne(v_temps if not cop else cop, sujet)
        if passif and sujet is None:
            pers = (3, "g", "m")
        if sujet is None and pers_herite and "Inf" in v.morph.get("VerbForm"):
            pers = pers_herite
        if v.lemma_ == "falloir":
            pers, sujet = (3, "g", "m"), None
        if imperatif:
            pers = imperatif if isinstance(imperatif, tuple) else (2, "s", "m")
        # avoir = chez X existe
        possession = lemme_v == "avoir" and not cop
        # « il y a un chat » : exister, sans possesseur ; ce qui existe est le sujet (w)
        existentiel = possession and any(cle(c) == "y" for c in enfants) and (sujet is None or cle(sujet) == "il")
        if existentiel:
            sujet = None
        predicat_nominal = cop is not None and v.pos_ in ("NOUN", "PROPN", "PRON") and any(
            x.dep_ == "case" for x in v.children)

        def reflechi(c):
            k = cle(c)
            return k == "se" or (k in ("me", "te", "nous", "vous") and PRONOMS[k][1][:2] == pers[:2])

        for c in enfants:
            d, low = c.dep_, c.text.lower()
            if d in ("xcomp", "ccomp", "advcl", "dep") and c.pos_ in ("NOUN", "PROPN")                     and any(x.dep_ == "case" for x in c.children):
                d = "obl"            # « dort devant la porte » : un nom avec préposition est un complément
            if d in ("punct", "cop", "aux:tense", "aux", "aux:pass", "mark", "case", "cc", "fixed"):
                continue
            if c is sujet or c is patient:
                continue
            if existentiel and cle(c) == "y":
                continue
            if predicat_nominal and d in ("det", "amod", "nmod", "nummod", "acl:relcl", "acl"):
                continue          # précisions du nom de lieu, déjà rendues avec lui
            # devant un infinitif (« à ne plus comprendre »), spaCy ne marque pas la polarité
            if d == "advmod" and ("Neg" in c.morph.get("Polarity") or low in ("ne", "n'", "n’")
                                  or low in NEG and any(x.text.lower() in ("ne", "n'", "n’") for x in enfants)):
                neg_toks.append(c)
                if low in ("ne", "n'"):
                    neg_ne = True
                    neg = neg or ["ʔa"]
                elif low in NEG:
                    neg = [NEG[low]]
                    parfait = parfait or low in ("jamais", "encore")   # « je n'ai jamais vu »
                continue
            if d == "advmod" and low == "encore":
                if any("Neg" in x.morph.get("Polarity") for x in enfants):
                    neg = [NEG["encore"]]
                else:
                    passe = "Past" in v.morph.get("Tense") and "Part" in v.morph.get("VerbForm") and not cop
                    particules_v = particules_v + ["ǀu" if passe else "ǀe"]
                    self.noter("temps", [c], particules_v[-1:], "« encore » : particule de phase après le verbe")
                continue
            if d == "advmod" and low == "peu" and self.un_peu:
                adverbes.append(racine("petit"))       # « un peu » : petit, placé devant le verbe
                self.noter("adverbe", [c], adverbes[-1:], "« un peu » : la qualité « petit » devant le verbe")
                continue
            if d == "advmod" and low in HABITUEL:
                aspect = "u"                         # « souvent » : aspect habituel de la trame A
                self.noter("temps", [c], [], f"« {c.text} » : pas de mot, l'aspect habituel (voyelle u) "
                                             "passe dans la trame A du verbe")
                continue
            if d == "advmod" and low in PARFAIT:
                parfait = True                       # « déjà » : présent accompli (sa)
                self.noter("temps", [c], [], f"« {c.text} » : pas de mot, le verbe prend -sa "
                                             "(présent, avant la référence : c'est fait)")
                continue
            if c.lemma_ == "habitude" and any(x.text.lower() in ("d'", "d’") for x in c.children):
                aspect = "u"                         # « d'habitude »
                self.noter("temps", list(c.subtree), [], "« d'habitude » : aspect habituel (voyelle u) dans la trame A")
                continue
            if (d.startswith("obl") or d == "obj") and any(x.text.lower() in ("chaque", "tous", "toutes")
                                                           for x in c.children) and chercher(c.lemma_) \
                    and chercher(c.lemma_)[-1] in RACINES_TEMPS:
                aspect = "u"                         # « chaque jour », « tous les matins »
                self.noter("temps", [y for y in c.subtree if y.dep_ != "nmod" and y.head is c or y is c], [],
                           f"« {c.text} » répété : aspect habituel (voyelle u) dans la trame A")
                for x in c.children:
                    if x.dep_ == "nmod" and x.pos_ == "NOUN" and any(y.text.lower() in ("du", "des", "de")
                                                                     for y in x.children if y.dep_ == "case"):
                        du = any(y.text.lower() == "du" for y in x.children)
                        objets += self.groupe_nominal(x, "l", notes, nombre_force="o" if du else "i")
                continue
            if quantifie(c) is not None:             # « boire beaucoup d'eau »
                objets += self.groupe_nominal(c, "l", notes)
                continue
            if d in ("xcomp", "advmod") and categorie_nommee(c) == "ŋepa":
                objets += self.groupe_nominal(c, "l", notes)
                continue
            if d == "advmod":
                n_adv = len(adverbes)
                if low in ("demain", "hier", "aujourd'hui"):
                    temps_.append(racine(low) + "-ta")
                    self.noter("temps", [c], [temps_[-1]], "moment : nom de temps + trame -ta")
                elif low in CORREL:
                    adverbes.append(CORREL[low])
                elif low in ("plus", "moins", "très"):
                    continue
                else:
                    p = self.parties(c, notes)
                    if p:
                        mots = p[0] + [p[1] + ("-ta" if self.classe_compose(c) == "nom" else "")]
                        adverbes.append(" ".join(mots))
                    else:
                        adverbes.append(f"«{c.text}»")
                if len(adverbes) > n_adv:
                    self.noter("adverbe", [c], adverbes[-1].split(),
                               "adverbe : placé juste devant le verbe, qui prend l'accent")
                continue
            if c.pos_ == "PRON" and cle(c) in ("se", "me", "te", "nous", "vous") and d in ("obj", "iobj", "expl:comp"):
                if reflechi(c):
                    if not any(x.dep_ == "obj" and x is not c for x in enfants) and lemme_v not in ("appeler", "nommer"):
                        objets.append("pata-la")      # réfléchi : « se laver » = laver son corps
                        self.noter("objet", [c], ["pata-la"], "réfléchi : pata (corps) + trame d'objet")
                elif lemme_v in DATIF_VERBES or d == "iobj":
                    objets = self.groupe_nominal(c, "s", notes) + objets   # datif : « me dire »
                else:
                    objets += self.groupe_nominal(c, "l", notes)
                continue
            if d in ("obj", "iobj") and c.pos_ == "PRON" and cle(c) in CLITIQUES and lemme_v in DATIF_VERBES:
                objets = self.groupe_nominal(c, "s", notes) + objets   # datif : « me dire »
                continue
            for x in c.children if d in ("obj", "obl:arg", "obl", "obl:mod") else []:
                if x.dep_ == "nmod":
                    cx = next((y.text.lower() for y in x.children if y.dep_ == "case"), "")
                    if cx and cx not in ("de", "du", "des", "d'") and cx in PREP_ROLE:
                        stat, mouv = PREP_ROLE[cx]
                        lieux += self.groupe_nominal(x, mouv if lemme_v in MOUVEMENT else stat, notes)
            if d in ("obj",) and not possession:
                generique = lemme_v in AIMER and "Plur" in c.morph.get("Number") and any(
                    x.dep_ == "det" and x.text.lower() == "les" for x in c.children)
                objets += self.groupe_nominal(c, "l", notes, nombre_force="u" if generique else None)
            elif d == "obj" and possession:
                objets += self.groupe_nominal(c, "w", notes)
            elif d == "iobj":
                objets = self.groupe_nominal(c, "s", notes) + objets
            elif d.startswith("obl") or d == "nmod":
                cas = " ".join(x.text.lower() for x in c.children if x.dep_ in ("case", "fixed"))
                if cas in ("que", "qu'") or (c.pos_ == "PRON" and any(x.text.lower() in ("que", "qu'") for x in c.children)):
                    lieux += self.groupe_nominal(c, "n", notes)   # comparatif
                    continue
                prep_lieu = self.lieu_relatif(cas, c)
                if prep_lieu:
                    # « devant la maison » = le devant de la maison : mami-ka fomi-ta (comme 家の前に)
                    r = "s" if lemme_v in MOUVEMENT else "t"
                    mots_l = self.mots_lieu(prep_lieu, r)
                    lieux += self.groupe_nominal(c, "k", notes) + mots_l
                    prep_toks = [x for x in c.children if x.dep_ in ("case", "fixed")]
                    self.segments[-1]["fr"] = [w for w in self.segments[-1]["fr"]
                                               if w not in [x.text for x in prep_toks]]
                    self.noter("lieu", prep_toks, mots_l,
                               f"« {prep_lieu} de X » = le {prep_lieu} de X : X-ka + {' '.join(mots_l)}, comme 家の前に")
                    continue
                if cas in POSTPOS or cas.split(" ")[0] in POSTPOS:
                    lieux += self.groupe_nominal(c, "l", notes) + [POSTPOS.get(cas) or POSTPOS[cas.split(" ")[0]]]
                    continue
                cas = cas.split(" ")[0] if cas else ""
                # « manger du pain » : article partitif mal étiqueté en préposition -> objet non comptable
                det_def = any(x.dep_ == "det" and x.text.lower() in ("la", "l'", "l’") for x in c.children)
                partitif = cas in ("du", "des") or (cas in ("de", "d'") and det_def)
                if d in ("obl:arg", "obl:mod") and partitif and lemme_v not in MOUVEMENT \
                        and lemme_v not in SANS_PARTITIF and not possession and c.pos_ == "NOUN" \
                        and not any(x.dep_ == "obj" for x in enfants):
                    objets += self.groupe_nominal(c, "l", notes, nombre_force="i" if cas == "des" else "o")
                    continue
                if cas in ("à", "au", "aux") and lemme_v in DATIF_VERBES:
                    objets = self.groupe_nominal(c, "s", notes) + objets
                    continue
                if d == "obl:mod" and not cas and c.pos_ in ("NOUN", "ADV"):
                    temps_ += self.groupe_nominal(c, "t", notes)
                    continue
                stat, mouv = PREP_ROLE.get(cas, ("t", "s"))
                role = mouv if lemme_v in MOUVEMENT else stat
                tete_c = chercher(c.lemma_) or chercher(c.text)
                if cas in ("à", "au", "aux") and tete_c and tete_c[-1] in RACINES_TEMPS:
                    role = "t"          # « à l'aube », « à midi » : un moment, pas une direction
                if cas in ("en",) and c.lemma_ in MOIS:
                    temps_ += ["wuji-ta", nombre_puissances(MOIS.index(c.lemma_) + 1)]
                    self.noter("temps", list(c.subtree), temps_[-2:], "mois : wuji (mois) + trame -ta + son rang")
                    continue
                lieux += self.groupe_nominal(c, role, notes)
            elif d == "dep" and c.pos_ == "PRON" and any(x.text.lower() in ("que", "qu'") for x in c.children):
                lieux += self.groupe_nominal(c, "n", notes)
            elif d in ("advcl", "ccomp", "xcomp", "acl", "parataxis") and c.pos_ in ("VERB", "ADJ", "AUX", "NOUN"):
                marque = " ".join(x.text.lower() for x in c.children if x.dep_ in ("mark", "fixed"))
                if c.dep_ == "parataxis" and c.pos_ == "VERB" and "Inf" in c.morph.get("VerbForm"):
                    marque = "pour"
                cle_sub = next((k for k in SUBORDONNEES if marque.startswith(k)), None)
                if cle_sub is None and marque == "en":
                    cle_sub = "quand"
                if cle_sub is None and (d == "xcomp" and lemme_v in MOUVEMENT):
                    cle_sub = "pour"
                if cle_sub is None and d in ("ccomp", "xcomp"):
                    cle_sub = "que"
                if cle_sub:
                    fin_sub = {"si": [], "quand": ["ʘ", "nipa-ta"], "parce": ["ʘ", "malu"], "sans": ["ʘ", "loke"],
                               "pour": ["ʘ", "miki"], "que": ["ʘ", "pali-la"]}[cle_sub]
                    self.noter("subordonnée", [x for x in c.children if x.dep_ in ("mark", "fixed")],
                               fin_sub, SUBORDONNEES[cle_sub])
                if marque.startswith("si"):
                    t_main = "ka" if self.forme_verbale(v, pers, [], lemme=lemme_v)[1].endswith("-ka") else None
                    sub_avant += self.proposition(c, notes, mode_force="we", temps_force=t_main) + [","]
                elif marque.startswith(("quand", "lorsque")) or (marque == "en" and "Part" in c.morph.get("VerbForm")):
                    sub_avant += ["ʘ"] + self.proposition(c, notes, pers_herite=pers) + ["nipa-ta"]
                elif marque.startswith("parce"):
                    sub_avant += ["ʘ"] + self.proposition(c, notes) + ["malu", ","]
                elif marque.startswith("sans") and "sans" in POSTPOS:
                    sub_avant += ["ʘ"] + self.proposition(c, notes, pers_herite=pers) + [POSTPOS["sans"], ","]
                elif marque.startswith(("pour", "afin")) or (d == "xcomp" and lemme_v in MOUVEMENT):
                    objets += ["ʘ"] + self.proposition(c, notes, pers_herite=pers) + ["miki"]
                elif d in ("ccomp", "xcomp") or marque.startswith("que"):
                    objets += ["ʘ"] + self.proposition(c, notes, pers_herite=pers) + ["pali-la"]
                else:
                    apres += [","] + self.proposition(c, notes, pers_herite=pers)
            elif d == "conj" and c.pos_ in ("VERB", "AUX"):
                self.noter("autre", [x for x in c.children if x.dep_ == "cc"], ["tapi"],
                           "« et » entre deux propositions : tapi")
                apres += ["tapi"] + self.proposition(c, notes, imperatif=imperatif, pers_herite=pers)
            elif d in ("nmod", "appos", "expl:comp", "expl:subj"):
                continue
            elif d == "nsubj" or d == "flat:name" or (c.pos_ == "PROPN" and lemme_v in ("appeler", "nommer")):
                continue
            elif low in CORREL:
                adverbes.append(CORREL[low])        # « Où vas-tu ? »
            else:
                notes.append(f"élément ignoré : {c.text} ({d})")
        # sujet
        sujet_mots = []
        if sujet is not None and not relative or (sujet is not None and relative and sujet.lemma_.lower() not in ("qui", "que", "dont", "lequel")):
            st = cle(sujet)
            if possession:
                sujet_mots = self.groupe_nominal(sujet, "k", notes)
            elif st in PRONOMS and st not in ("elle", "elles") and sujet.i not in self.noms:
                # pronom sujet déjà porté par le verbe (seul le féminin apporte une info)
                self.noter("sujet", [sujet], [], "pronom sujet : pas de mot, la personne est portée par le verbe "
                                                 "(trame C, ou -n pour il/elle)")
            elif lemme_v in ("pleuvoir", "neiger", "falloir"):
                pass
            elif lemme_v in ("appeler", "nommer") and relative:
                pass
            else:
                sujet_mots = self.groupe_nominal(sujet, "w", notes)
        if neg_herite and not neg:
            neg = list(neg_herite)
        if "ǁa" in particules_v:
            objets = [w[:-2] + "l" + w[-1] if re.fullmatch(r"r[a-zŋ]+-s[aeiou]", w) else w for w in objets]
        if patient is not None:
            mots_patient = self.groupe_nominal(patient, "l", notes)
            if principale and sujet is not None:
                self.topique = mots_patient          # « ho teke-la, ripa-ka liki-wa suwun-pi »
            else:
                objets = mots_patient + objets       # « teke-la suwu-ku-pi » : le livre a été écrit
        # « ne … rien / personne / jamais » : le mot négatif suffit, pas de ʔa en plus
        if neg == ["ʔa"] and neg_ne and any(w.split("-")[0].lower() in CORREL_NEGATIFS
                                            for w in objets + lieux + adverbes + sujet_mots):
            neg = []
        if lemme_v in ("appeler", "nommer"):
            nom = next((c for c in enfants if c.pos_ == "PROPN"), None)
            if nom is not None:
                objets = ["ǃ", api(self.noms.get(nom.i, nom.text)), accentuer("lama-la")]
                self.noter("objet", [nom] + [c for c in enfants if cle(c) == "se"], objets,
                           "s'appeler : lanu (nom) employé comme verbe, le nom propre en objet (ǃ … LAma-la)")
        # verbe
        mode = modal or mode_force
        if possession:
            # « j'avais un chat », « il eut un fils » : exister, au temps du verbe avoir
            mods, verbe, parts = self.forme_verbale(v_temps, (3, "s", "m"), notes, lemme="exister", mode_force=mode,
                                                    temps_force=temps_force, aspect=aspect, parfait=parfait)
        elif cop is not None and v.pos_ in ("NOUN", "PROPN", "PRON") and any(
                x.dep_ == "case" for x in v.children):
            cas = " ".join(x.text.lower() for x in v.children if x.dep_ in ("case", "fixed"))
            prep_lieu = self.lieu_relatif(cas, v)
            if prep_lieu:
                lieux += self.groupe_nominal(v, "k", notes) + self.mots_lieu(prep_lieu, "t")
            else:
                lieux += self.groupe_nominal(v, PREP_ROLE.get(cas.split()[0], ("t", "s"))[0], notes)
            mods, verbe, parts = self.forme_verbale(cop, pers, notes, lemme="exister", mode_force=mode,
                                                    temps_force=temps_force, aspect=aspect, parfait=parfait)
        elif lemme_v == "faire" and sujet is not None and cle(sujet) == "il" and not objets[2:] and any(
                c.lemma_ in METEO for c in enfants if c.dep_ in ("obj", "xcomp", "amod")):
            # « il fait chaud » : la qualité devient le verbe, sans sujet (kawin)
            q = next(c for c in enfants if c.lemma_ in METEO and c.dep_ in ("obj", "xcomp", "amod"))
            objets = []
            mods, verbe, parts = self.forme_verbale(v, pers, notes, lemme=q.lemma_, mode_force=mode,
                                                    temps_force=temps_force, aspect=aspect, parfait=parfait)
        elif cop is not None and v.pos_ in ("ADJ", "NOUN"):
            mods, verbe, parts = self.forme_verbale(cop, pers, notes, lemme=v.lemma_, mode_force=mode,
                                                    temps_force=temps_force, aspect=aspect, parfait=parfait)
        else:
            mods, verbe, parts = self.forme_verbale(v_temps, pers, notes, lemme=lemme_v, mode_force=mode,
                                                    temps_force=temps_force, aspect=aspect, parfait=parfait,
                                                    decalage=decalage)
        parts = parts + [x for x in particules_v if x not in parts]
        if adverbes or mods:
            verbe = accentuer(verbe)
        self.noter_verbe(v, v_temps, cop, faire, lemme_v, mods, verbe, parts, possession, predicat_nominal)
        if neg:
            self.noter("négation", neg_toks, neg, "négation : coup de glotte + ton haut, juste devant le verbe "
                                                  "(ʔa pas, ʔe pas encore, ʔi pas du tout, ʔo plus, ʔu jamais)")
        return sub_avant + sujet_mots + temps_ + lieux + objets + neg + adverbes + mods + [verbe] + parts + apres

    def lieu_relatif(self, cas, doc_tok):
        """Préposition de lieu du groupe -> nom de lieu du lexique (devant, autour…), ou None."""
        prep = next((PREP_LIEU[x] for x in cas.split(" ") if x in PREP_LIEU), None)
        if prep == "devant" and doc_tok is not None:
            rang = [t.i for t in doc_tok.doc if t.text.lower() == "devant"]
            cas_tok = next((x for x in doc_tok.children if x.text.lower() == "devant"), None)
            if cas_tok is not None and cas_tok.i in rang and rang.index(cas_tok.i) < len(self.locutions):
                prep = self.locutions[rang.index(cas_tok.i)] or prep
        return prep if prep and chercher(prep) else None

    @staticmethod
    def mots_lieu(prep, r):
        """« autour », rôle t -> ['muni', 'WOwu-ta'] : précisions du composé, puis le nom de lieu."""
        p = chercher(prep)
        mots = p[:-1] + [f"{p[-1]}-{r}a"]
        return mots[:-1] + [accentuer(mots[-1])] if len(mots) > 1 else mots

    def futur_ecrit(self, v):
        w = self.texte_original(v).lower()
        return bool(re.search(r"(rai|ras|ra|rons|rez|ront)$", w))

    def noter_verbe(self, v, v_temps, cop, faire, lemme_v, mods, verbe, parts, possession, predicat_nominal):
        try:
            from langue.inverse import expliquer_verbe, PHASE, VALENCE_TXT
        except ImportError:
            from inverse import expliquer_verbe, PHASE, VALENCE_TXT
        toks = {v, v_temps}
        for tete in (v, v_temps):
            for c in tete.children:
                if c.dep_ in ("aux:tense", "aux:pass", "aux", "cop") or (c.lemma_ == lemme_v and est_infinitif(c)):
                    toks.add(c)
                    toks.update(x for x in c.children if x.dep_ in ("aux:tense", "aux"))
                if c.dep_ in ("xcomp", "ccomp") and c.lemma_ == lemme_v:
                    toks.update(x for x in c.children if x.dep_ in ("mark",) and x.text.lower() in ("à", "de", "d'"))
        if faire is not None:
            toks.add(faire)
        if predicat_nominal:
            toks = {cop}
        ex = [expliquer_verbe(verbe)]
        if possession:
            ex = ["avoir = « chez X, il existe » : le possesseur prend -ka et le verbe est tuki (exister)"]
        elif predicat_nominal:
            ex.insert(0, "« être » + lieu : tuki (exister)")
        elif cop is not None:
            ex.insert(0, "« être » + qualité : la qualité devient le verbe")
        for p in parts:
            if p in PHASE:
                ex.append(f"{p} : {PHASE[p][0]} {PHASE[p][1]} (particule de phase)")
            elif p in VALENCE_TXT:
                ex.append(f"{p} : {VALENCE_TXT[p]}")
        if mods:
            ex.append("précision devant le verbe (verbe composé), le verbe prend l'accent")
        self.noter("verbe", sorted(toks, key=lambda x: x.i), mods + [verbe] + parts, " · ".join(e for e in ex if e))

    def corriger_lemmes(self, doc):
        """spaCy se trompe parfois de lemme (« donne » au lieu de « donner ») : on devine l'infinitif."""
        for t in doc:
            # « il vit dans la maison » : vivre (un lieu, pas d'objet), pas voir
            if t.text.lower() in ("vit", "vis", "vivent") and t.lemma_ == "voir"                     and not any(c.dep_ == "obj" for c in t.children)                     and any(c.dep_.startswith("obl") for c in t.children):
                t.lemma_ = "vivre"
            # « je serai content » : spaCy lit « conter » ; avec une copule, c'est la qualité du lexique
            cop = next((c for c in t.children if c.dep_ in ("cop", "aux:pass") and c.lemma_ == "être"), None)
            qual = next((x for x in (t.text.lower(), t.lemma_) if classe(x) == "qualité"), None)
            if cop is not None and t.pos_ == "VERB" and qual and classe(t.lemma_) != "verbe":
                t.lemma_, t.pos_ = qual, "ADJ"
                cop.dep_ = "cop"
            if t.text.lower() in FORMES_AVOIR and t.lemma_ not in ("avoir",):
                t.lemma_ = "avoir"
                if t.pos_ not in ("VERB", "AUX"):
                    t.pos_ = "VERB"
            lus = formes().get(t.text.lower(), []) if t.pos_ == "VERB" and t.i not in self.substituts else []   # pas le mot de secours
            if lus and t.lemma_ not in {x[0] for x in lus} | set(MODAUX) | {"avoir", "être"}:
                t.lemma_ = next((x[0] for x in lus if x[1] == "présent"), lus[0][0])
            if t.pos_ in ("VERB", "AUX") and not chercher(t.lemma_) and t.lemma_ not in MODAUX                     and t.lemma_ not in ("avoir", "être"):
                guess = self.infinitif(t.lemma_) or self.infinitif(t.text)
                if guess and classe(guess) == "verbe":
                    t.lemma_ = guess
        return doc

    @staticmethod
    def infinitif(mot):
        m = mot.lower()
        cands = [m + "r", m[:-1] + "er", m + "re", m[:-1] + "ir", m[:-1] + "re", m[:-2] + "er", m]
        for c in cands:
            if chercher(c) and classe(c) == "verbe":
                return c
        return None

    def idiomes(self, phrase):
        """« J'ai hâte de partir » -> « Je veux beaucoup partir » (même personne, même temps)."""
        def remplacer(m):
            elide, aux, nom = m.group(1), m.group(2), m.group(3).lower()
            avoir = next(((tps, p) for inf, tps, p in formes().get(aux.lower(), []) if inf == "avoir"), None)
            if avoir is None:
                return m.group(0)
            verbe, adverbe = IDIOMES_AVOIR[nom]
            forme = CJ.conjuguer(verbe, *avoir)
            sujet = ("Je " if elide[0].isupper() else "je ") if elide else ""
            if not elide and aux[0].isupper():
                forme = forme.capitalize()
            self.originaux[verbe] = f"{aux} {nom}"
            return f"{sujet}{forme} {adverbe + ' ' if adverbe else ''}"
        phrase = IDIOME_RE.sub(remplacer, phrase)
        return IDIOME_NOM_RE.sub(lambda m: remplacer(m) + ARTICLE_IDIOME[m.group(4).lower()]
                                 if remplacer(m) != m.group(0) else m.group(0), phrase)

    @staticmethod
    def forme_imperative(mot):
        """« viens » -> ('venir', personne) ; personne = (2, s), (2, p) ou (1, p) ; None sinon."""
        w = mot.lower().replace("’", "'")
        for inf, temps, p in formes().get(w, []):
            if temps == "présent" and p in (1, 3, 4):
                return inf, {1: (2, "s", "m"), 3: (1, "p", "m"), 4: (2, "p", "m")}[p]
            if temps == "présent" and p == 0 and inf.endswith("er"):
                return inf, (2, "s", "m")                    # mange, range, va
            if temps == "présent" and inf == "aller" and w == "va":
                return inf, (2, "s", "m")
            if temps == "subjonctif" and inf in ("être", "avoir", "savoir", "vouloir") and p in (1, 3, 4):
                return inf, {1: (2, "s", "m"), 3: (1, "p", "m"), 4: (2, "p", "m")}[p]   # sois, ayez
        return None

    def imperatif(self, phrase):
        """« Range ta chambre et lave-toi les mains ! » -> (« Il faut ranger ... et se laver ... », personne)

        Reconnaît l'impératif à sa forme (un verbe du lexique en tête, sans sujet), avec ou sans « ! » :
        « Viens ici », « Ne parle pas ! », « Écoutez-moi », « Ne le mange pas ».
        """
        ph = phrase.strip()
        if ph.endswith("?"):
            return None
        segs = re.split(r"\s+et\s+", ph.rstrip("!. ").strip())
        out, pers = [], None
        for seg in segs:
            seg = seg.replace("’", "'")
            neg = re.match(r"(?i)^(?:ne\s+|n')(.*)$", seg)
            mots = (neg.group(1) if neg else seg).split()
            clit = []
            while neg and len(mots) > 1 and mots[0].lower() in ("le", "la", "les", "lui", "leur", "me", "te",
                                                                 "nous", "vous", "y", "en", "l'", "m'", "t'"):
                clit.append(mots.pop(0).lower())
            if not mots:
                return None
            v, *apres_tiret = re.split(r"-(?:t-)?", mots[0])
            if "'" in v:
                if not neg:
                    return None            # « J'aime… » : sujet élidé
                v_cl, v = v.split("'", 1)
                clit.append(v_cl.lower() + "'")
            mot_neg = ""
            if neg:
                if len(mots) > 1 and mots[1].lower() in NEG:
                    mot_neg = mots.pop(1).lower()
                else:
                    mot_neg = "pas"
            f = self.forme_imperative(v)
            if f is None or v.lower() in PRONOMS or v.lower() in POSSESSIFS:
                return None
            if not neg and not apres_tiret and len(mots) > 1 and mots[1].lower() in formes():
                return None            # « Marie parle » : un nom suivi de son verbe, pas un impératif
            inf, p_seg = f
            self.originaux[inf] = v
            pers = pers or p_seg
            refl = ""
            for pr in (x.lower() for x in apres_tiret):
                if pr in ("toi", "te"):
                    refl = "se "                      # « lave-toi »
                elif pr in ("vous", "nous") and pr == {(2, "p"): "vous", (1, "p"): "nous"}.get(p_seg[:2]):
                    refl = "se "                      # « lavez-vous » : réfléchi
                elif pr == "moi":
                    clit.append("me")
                elif pr in ("le", "la", "les", "lui", "leur", "y", "en", "nous", "vous"):
                    clit.append(pr)
            clit = [{"l'": "le", "m'": "me", "t'": "te"}.get(c, c) for c in clit]
            debut = (f"ne {mot_neg} " if neg else "") + refl + " ".join(clit)
            out.append(f"{debut} {inf} {' '.join(mots[1:])}".strip())
        if not out:
            return None
        texte = "Il faut " + " et ".join(out) + "."
        texte = re.sub(r"\b([mtsl])e (?=[aeiouyéèêàâîôûh])", r"\1'", texte)
        texte = re.sub(r"\bla (?=[aeiouyéèêàâîôû])", "l'", texte)
        return texte, pers

    def traduire(self, phrase, _interne=False):
        if not _interne:
            self.segments, self.originaux = [], {}
        phrase = preparer(phrase)
        # heures, jours, dates : traduits à part, placés en tête (voir horaires.py)
        morceaux = re.split(r"(?<=[.!?…])\s+(?=[A-ZÉÈÀÂ«])", phrase)
        if len(morceaux) > 1 and any(horaires.extraire(x, lire_nombre)[1] for x in morceaux):
            rendus = [self.traduire(x, _interne=True) for x in morceaux]
            return " ".join(r[0].rstrip(".") + "." for r in rendus), [n for r in rendus for n in r[1]]
        reste, moments, etat = horaires.extraire(phrase, lire_nombre)
        if moments:
            mots = horaires.ecrire(moments, nom_temps, nombre_puissances, "wa" if etat else "ta")
            self.noter("temps", [], mots, "heure, jour ou date : le nombre après le nom donne le rang")
            suite, notes = self.traduire(reste, _interne=True) if reste else ("", [])
            tete = " ".join(mots)
            if not suite:
                return tete, notes
            premier, _, apres = suite.partition(" ")
            if premier in ("ha", "he", "hi", "ho"):      # la particule de phrase reste en tête
                return f"{premier} {tete}, {apres}", notes
            return f"{tete}, {suite}", notes
        if m := INTERJECTION_RE.match(phrase):
            mot = INTERJECTIONS[m[1].lower()]
            tete = " ".join(chercher(mot)) if mot else "hi"
            self.noter("autre", [m[1]], tete.split(), "réponse ou exclamation placée en tête")
            suite, notes = self.traduire(m[2], _interne=True) if m[2] else ("", [])
            return f"{tete}, {suite}" if suite else tete, notes
        if m := INTERPELLATION_RE.match(phrase):
            debut, notes = self.traduire(m[1] + m[3] + (m[4] or "."), _interne=True)
            qui, autres = self.traduire(m[2][0].upper() + m[2][1:] + ".", _interne=True)
            return f"{debut}, {qui}", notes + autres
        # incise : « dit le juge » (spaCy attend le sujet avant le verbe)
        phrase = INCISE_NOM_RE.sub(lambda m: f"{m[3].strip()} {m[1].lower()} {m[2] or ''}".strip() + m[4], phrase)
        # « Je pense donc je suis » : deux propositions, chacune avec son verbe
        une = len(re.findall(r"[.!?](?=\s|$)", phrase.strip())) <= 1 and not phrase.strip().endswith(("?", "!"))
        m = re.search(r",?\s+\b(donc|mais|puis|ensuite)\s+", phrase) if une else None
        if m:
            gauche, droite = phrase[:m.start()], phrase[m.end():]
            F = formes()
            if all(any(w.lower() in F for w in re.findall(r"[\w'’]+", x.replace("'", " ").replace("’", " ")))
                   for x in (gauche, droite)):
                self.segments, self.originaux = [], {}
                g, n1 = self.traduire(gauche, _interne=True)
                self.noter("autre", [m.group(1)], [racine(LIENS_PROP[m.group(1)])],
                           f"« {m.group(1)} » entre deux propositions : un mot-outil placé entre elles")
                d, n2 = self.traduire(droite, _interne=True)
                return f"{g} {racine(LIENS_PROP[m.group(1)])} {d}", n1 + n2
        notes = []
        phrase = re.sub(r"(?i)\best-ce qu(?:e\s+|')", "", phrase).strip()
        phrase = phrase[:1].upper() + phrase[1:]
        if phrase.rstrip().endswith("?"):
            phrase = INVERSION.sub(lambda m: f"{m.group(2)} {m.group(1).lower()}", phrase)   # « vois-tu » -> « tu vois »
        self.un_peu = bool(UN_PEU.search(phrase))
        phrase = UN_PEU.sub("peu", phrase)        # spaCy coupe la phrase devant « un peu »
        phrase = self.idiomes(phrase)
        imp = self.imperatif(phrase) if len(re.findall(r"[.!?](?=\s|$)", phrase.strip())) <= 1 else None
        if imp:
            doc = self.analyser(imp[0])
            racine_ph = next(doc.sents).root
            cible = next((c for c in racine_ph.children if c.dep_ in ("xcomp", "ccomp", "csubj")), None)
            if cible is not None:
                # « Il faut ne pas parler » : spaCy rattache parfois la négation à « faut »
                neg = [NEG[c.text.lower()] for c in racine_ph.children
                       if c.dep_ == "advmod" and c.text.lower() in NEG and "Neg" in c.morph.get("Polarity")]
                mots = ["he"] + self.proposition(cible, notes, imperatif=imp[1], neg_herite=neg[:1])
                self.noter("phrase", ["!"] if phrase.strip().endswith("!") else [], ["he"],
                           "ordre : particule he en tête, verbe à la 2e personne (pas de forme spéciale)")
                return " ".join(mots).replace(" ,", ","), notes
        # « autour du soleil » -> « devant le soleil » pour spaCy ; la vraie locution est retenue
        self.locutions = []

        def locution(m):
            self.locutions.append(LOCUTIONS[m.group(1).lower()])
            return "devant " + ARTICLE_APRES[m.group(2).lower()]
        morceaux, pos = [], 0
        for m in re.finditer(r"\bdevant\b|" + LOCUTION_RE.pattern, phrase, re.I):
            if m.group(0).lower() == "devant":
                self.locutions.append(None)
            else:
                morceaux.append(phrase[pos:m.start()] + locution(m))
                pos = m.end()
        phrase = "".join(morceaux) + phrase[pos:] if morceaux else phrase
        doc = self.analyser(phrase)
        sortie = []
        for sent in doc.sents:
            racine_ph = sent.root
            if racine_ph.pos_ == "PUNCT":
                continue
            # groupe nominal seul (titre, réponse courte) : « La maison de l'ermite. »
            if racine_ph.pos_ in ("NOUN", "PROPN") and not any(
                    t.pos_ in ("VERB", "AUX") or t.dep_ == "cop" for t in sent):
                sortie.append(" ".join(self.groupe_nominal(racine_ph, "w", notes)))
                continue
            fin = sent.text.strip()[-1:] if sent.text.strip() else ""
            particule = []
            sujet = any(c.dep_.startswith("nsubj") for c in racine_ph.children)
            imperatif = ("Imp" in racine_ph.morph.get("Mood")) or (fin == "!" and not sujet and racine_ph.i == sent.start)
            if fin == "?":
                particule = ["ha"]
            elif imperatif:
                particule = ["he"]
            elif fin == "!":
                particule = ["hi"]
            marque = next((c.text.lower() for c in racine_ph.children if c.dep_ == "mark"), "")
            vraie = next((c for c in racine_ph.children if c.dep_ == "advcl" and c.pos_ in ("VERB", "AUX")
                          and not any(x.dep_ == "mark" for x in c.children)), None)
            if marque in ("quand", "lorsque", "lorsqu'", "si", "s'", "parce") and vraie is not None:
                sub = self.proposition(racine_ph, notes, exclure=(vraie,),
                                       mode_force="we" if marque in ("si", "s'") else None)
                if marque in ("si", "s'"):
                    avant = sub + [","]
                elif marque == "parce":
                    avant = ["ʘ"] + sub + ["malu", ","]
                else:
                    avant = ["ʘ"] + sub + ["nipa-ta"]
                mots = particule + avant + self.proposition(vraie, notes)
            else:
                self.topique = None
                corps = self.proposition(racine_ph, notes, imperatif=imperatif, principale=True)
                mots = particule + (["ho"] + self.topique + [","] if self.topique else []) + corps
                if self.topique:
                    self.noter("phrase", [], ["ho"], "pas de passif : l'objet passe en topique avec ho, "
                                                     "l'agent (« par X ») devient le sujet")
            if particule:
                self.noter("phrase", [fin] if fin in "?!" else [], particule,
                           {"ha": "question : particule ha en tête de phrase", "he": "ordre : particule he en tête",
                            "hi": "exclamation : particule hi en tête"}[particule[0]])
            sortie.append(" ".join(mots).replace(" ,", ",").replace(",,", ",").strip(" ,"))
        if len(sortie) > 1:      # plusieurs phrases : le point les sépare (le type est déjà dans h-)
            return " ".join(s + "." for s in sortie), notes
        return " ".join(sortie), notes


def main():
    args = sys.argv[1:]
    muet = "--muet" in args
    sens = "inverse" if "--inverse" in args else "fr" if "--fr" in args else "auto"
    args = [a for a in args if a not in ("--muet", "--inverse", "--fr")]
    try:
        from langue import inverse
    except ImportError:
        import inverse
    tr = Traducteur()
    parler = None
    if not muet:
        try:
            try:
                from langue.synth import dire, en_wav_lire
            except ImportError:
                from synth import dire, en_wav_lire
            parler = lambda t: en_wav_lire(*dire(t))
        except Exception as e:  # espeak absent, etc.
            print(f"(synthèse vocale indisponible : {e})")

    def un(ph):
        if sens == "inverse" or (sens == "auto" and inverse.est_dans_la_langue(ph)):
            res, notes, gl = inverse.traduire(ph)
            print("\n  " + res + "\n  (" + gl + ")")
            for n in notes:
                print("  ! " + n)
            if parler:
                try:
                    parler(ph.replace("«", "").replace("»", ""))
                except Exception as e:
                    print(f"  (son : {e})")
            return
        res, notes = tr.traduire(ph)
        print("\n  " + res)
        for n in notes:
            print("  ! " + n)
        if parler:
            try:
                parler(res.replace("«", "").replace("»", ""))
            except Exception as e:
                print(f"  (son : {e})")

    if args:
        un(" ".join(args))
    else:
        print("Tape une phrase en français (Entrée vide pour quitter).")
        while True:
            try:
                ph = input("\n> ").strip()
            except EOFError:
                break
            if not ph:
                break
            un(ph)


if __name__ == "__main__":
    main()
