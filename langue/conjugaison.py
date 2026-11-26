"""Petit conjugueur français, hors ligne, pour le traducteur inverse.

Couvre les trois groupes, les changements d'orthographe courants (mange/mangeons,
lance/lançons, lève, jette, paie, espère) et les irréguliers des verbes du lexique.
Personnes : 0 je, 1 tu, 2 il/elle/on, 3 nous, 4 vous, 5 ils/elles.
"""

# présent (6 formes), radical du futur, participe passé, subjonctif (6 formes, facultatif)
IRREG = {
    "être": ("suis es est sommes êtes sont", "ser", "été", "sois sois soit soyons soyez soient"),
    "avoir": ("ai as a avons avez ont", "aur", "eu", "aie aies ait ayons ayez aient"),
    "aller": ("vais vas va allons allez vont", "ir", "allé", "aille ailles aille allions alliez aillent"),
    "faire": ("fais fais fait faisons faites font", "fer", "fait", "fasse fasses fasse fassions fassiez fassent"),
    "dire": ("dis dis dit disons dites disent", None, "dit", None),
    "voir": ("vois vois voit voyons voyez voient", "verr", "vu", "voie voies voie voyions voyiez voient"),
    "savoir": ("sais sais sait savons savez savent", "saur", "su", "sache saches sache sachions sachiez sachent"),
    "venir": ("viens viens vient venons venez viennent", "viendr", "venu",
              "vienne viennes vienne venions veniez viennent"),
    "tenir": ("tiens tiens tient tenons tenez tiennent", "tiendr", "tenu",
              "tienne tiennes tienne tenions teniez tiennent"),
    "prendre": ("prends prends prend prenons prenez prennent", None, "pris",
                "prenne prennes prenne prenions preniez prennent"),
    "mettre": ("mets mets met mettons mettez mettent", None, "mis", None),
    "boire": ("bois bois boit buvons buvez boivent", None, "bu", "boive boives boive buvions buviez boivent"),
    "vivre": ("vis vis vit vivons vivez vivent", None, "vécu", None),
    "suivre": ("suis suis suit suivons suivez suivent", None, "suivi", None),
    "mourir": ("meurs meurs meurt mourons mourez meurent", "mourr", "mort",
               "meure meures meure mourions mouriez meurent"),
    "courir": ("cours cours court courons courez courent", "courr", "couru", None),
    "connaître": ("connais connais connaît connaissons connaissez connaissent", None, "connu", None),
    "naître": ("nais nais naît naissons naissez naissent", None, "né", None),
    "craindre": ("crains crains craint craignons craignez craignent", None, "craint", None),
    "rire": ("ris ris rit rions riez rient", None, "ri", None),
    "coudre": ("couds couds coud cousons cousez cousent", None, "cousu", None),
    "ouvrir": ("ouvre ouvres ouvre ouvrons ouvrez ouvrent", None, "ouvert", None),
    "couvrir": ("couvre couvres couvre couvrons couvrez couvrent", None, "couvert", None),
    "souffrir": ("souffre souffres souffre souffrons souffrez souffrent", None, "souffert", None),
    "offrir": ("offre offres offre offrons offrez offrent", None, "offert", None),
    "pouvoir": ("peux peux peut pouvons pouvez peuvent", "pourr", "pu",
                "puisse puisses puisse puissions puissiez puissent"),
    "vouloir": ("veux veux veut voulons voulez veulent", "voudr", "voulu",
                "veuille veuilles veuille voulions vouliez veuillent"),
    "devoir": ("dois dois doit devons devez doivent", "devr", "dû", "doive doives doive devions deviez doivent"),
    "croire": ("crois crois croit croyons croyez croient", None, "cru", "croie croies croie croyions croyiez croient"),
    "lire": ("lis lis lit lisons lisez lisent", None, "lu", None),
    "écrire": ("écris écris écrit écrivons écrivez écrivent", None, "écrit", None),
    "conduire": ("conduis conduis conduit conduisons conduisez conduisent", None, "conduit", None),
    "construire": ("construis construis construit construisons construisez construisent", None, "construit", None),
    "cuire": ("cuis cuis cuit cuisons cuisez cuisent", None, "cuit", None),
    "recevoir": ("reçois reçois reçoit recevons recevez reçoivent", "recevr", "reçu",
                 "reçoive reçoives reçoive recevions receviez reçoivent"),
    "asseoir": ("assieds assieds assied asseyons asseyez asseyent", "assiér", "assis", None),
    "battre": ("bats bats bat battons battez battent", None, "battu", None),
    "falloir": ("faut faut faut faut faut faut", "faudr", "fallu", "faille faille faille faille faille faille"),
    "sentir": ("sens sens sent sentons sentez sentent", None, "senti", None),
    "partir": ("pars pars part partons partez partent", None, "parti", None),
    "sortir": ("sors sors sort sortons sortez sortent", None, "sorti", None),
    "dormir": ("dors dors dort dormons dormez dorment", None, "dormi", None),
    "mentir": ("mens mens ment mentons mentez mentent", None, "menti", None),
    "servir": ("sers sers sert servons servez servent", None, "servi", None),
    "envoyer": ("envoie envoies envoie envoyons envoyez envoient", "enverr", "envoyé", None),
    "pleuvoir": ("pleut pleut pleut pleut pleut pleut", "pleuvr", "plu", "pleuve pleuve pleuve pleuve pleuve pleuve"),
    "plaire": ("plais plais plaît plaisons plaisez plaisent", None, "plu", None),
}
# verbes formés sur un irrégulier
PREFIXES = {"devenir": "venir", "revenir": "venir", "retenir": "tenir", "comprendre": "prendre",
            "apprendre": "prendre", "surprendre": "prendre", "promettre": "mettre", "permettre": "mettre",
            "reconnaître": "connaître", "sourire": "rire", "ressentir": "sentir", "combattre": "battre",
            "découvrir": "couvrir", "repartir": "partir", "endormir": "dormir", "revoir": "voir"}
# auxiliaire être
ETRE = {"aller", "venir", "devenir", "revenir", "arriver", "partir", "sortir", "entrer", "rentrer", "rester",
        "tomber", "mourir", "naître", "monter", "descendre", "retourner", "passer", "demeurer"}
DEUXIEME_GROUPE_NON = {"partir", "sortir", "dormir", "mentir", "servir", "sentir", "courir", "mourir",
                       "ouvrir", "couvrir", "souffrir", "offrir", "tenir", "venir", "cueillir", "fuir", "acquérir"}
E_GRAVE = ("lever", "acheter", "geler", "mener", "peser", "semer", "amener", "enlever", "achever", "élever")
DOUBLE = ("jeter", "appeler", "rappeler", "épeler")
TERM_PRES = {"er": "e es e ons ez ent", "ir": "is is it issons issez issent", "re": "s s  ons ez ent"}
TERM_IMP = "ais ais ait ions iez aient".split()
TERM_FUT = "ai as a ons ez ont".split()


def _base(inf):
    for p, b in PREFIXES.items():
        if inf == p:
            return b, inf[: len(inf) - len(b)]
    return inf, ""


def groupe(inf):
    if inf.endswith("er") and inf != "aller":
        return "er"
    if inf.endswith("ir") and inf not in DEUXIEME_GROUPE_NON and not inf.endswith("oir"):
        return "ir"
    return "re"


def _er_muet(inf, radical):
    """Radical devant une terminaison muette (je lève, je jette, je paie, j'espère)."""
    if inf.endswith(DOUBLE):
        return radical + radical[-1]
    if inf.endswith(E_GRAVE):
        i = radical.rfind("e")
        return radical[:i] + "è" + radical[i + 1:]
    if radical.endswith(("oy", "uy")) or radical.endswith("ay"):
        return radical[:-1] + "i"
    i = radical.rfind("é")
    if i >= 0 and i >= len(radical) - 3 and all(c not in "aeiouéèy" for c in radical[i + 1:]):
        return radical[:i] + "è" + radical[i + 1:]
    return radical


def _er_dur(radical, term):
    """mange + ons -> mangeons ; lance + ons -> lançons."""
    if term[:1] in ("o", "a") or term[:1] == "â":
        if radical.endswith("g"):
            return radical + "e"
        if radical.endswith("c"):
            return radical[:-1] + "ç"
    return radical


def present(inf, p):
    base, pre = _base(inf)
    if base in IRREG:
        return pre + IRREG[base][0].split()[p]
    g = groupe(inf)
    term = TERM_PRES[g].split(" ")
    term = [t for t in term] if g != "re" else ["s", "s", "", "ons", "ez", "ent"]
    rad = inf[:-2]
    if g == "er":
        if p in (0, 1, 2, 5):
            rad = _er_muet(inf, rad)
        return _er_dur(rad, term[p]) + term[p]
    if g == "re" and p == 2 and not rad.endswith(("d", "t")):
        return rad + "t"
    return rad + term[p]


def imparfait(inf, p):
    base, pre = _base(inf)
    if base == "être":
        rad = "ét"
    else:
        nous = present(inf, 3)
        rad = nous[:-3] if nous.endswith("ons") else nous
        if base == "falloir":
            return "fallait"
    t = TERM_IMP[p]
    if groupe(inf) == "er" and t.startswith("i"):        # mangeons -> mangions, lançons -> lancions
        rad = rad[:-1] if rad.endswith("ge") else rad[:-1] + "c" if rad.endswith("ç") else rad
    return rad + t


def radical_futur(inf):
    base, pre = _base(inf)
    if base in IRREG and IRREG[base][1]:
        return pre + IRREG[base][1]
    if inf.endswith("er"):
        rad = inf[:-2]
        if inf.endswith(DOUBLE) or inf.endswith(E_GRAVE) or rad.endswith(("oy", "uy")):
            return _er_muet(inf, rad) + "er"
        return inf
    if inf.endswith("re"):
        return inf[:-1]
    return inf


def futur(inf, p):
    return radical_futur(inf) + TERM_FUT[p]


def conditionnel(inf, p):
    return radical_futur(inf) + TERM_IMP[p]


def subjonctif(inf, p):
    base, pre = _base(inf)
    if base in IRREG and IRREG[base][3]:
        return pre + IRREG[base][3].split()[p]
    if p in (3, 4):
        return imparfait(inf, p)
    ils = present(inf, 5)
    rad = ils[:-3]
    return rad + ["e", "es", "e", "", "", "ent"][p]


def participe(inf):
    base, pre = _base(inf)
    if base in IRREG:
        return pre + IRREG[base][2]
    g = groupe(inf)
    if g == "er":
        return inf[:-2] + "é"
    if g == "ir":
        return inf[:-2] + "i"
    if inf.endswith("ir"):
        return inf[:-2] + "i"
    return inf[:-2] + "u"


def participe_present(inf):
    nous = present(inf, 3)
    if inf == "être":
        return "étant"
    if inf == "avoir":
        return "ayant"
    if inf == "savoir":
        return "sachant"
    rad = nous[:-3] if nous.endswith("ons") else nous
    return _er_dur(rad, "ant") + "ant" if groupe(inf) == "er" else rad + "ant"


def auxiliaire(inf, pronominal=False):
    return "être" if pronominal or inf in ETRE else "avoir"


def accord(pp, genre="m", nombre="s"):
    if pp.endswith("é") or pp.endswith("i") or pp.endswith("u") or pp.endswith("t") or pp.endswith("s"):
        if pp.endswith("s") and nombre == "p":
            return pp + ("es" if genre == "f" else "")
        return pp + ("e" if genre == "f" else "") + ("s" if nombre == "p" else "")
    return pp


# passé simple : radical + série de terminaisons (a : mangea, i : finit, u : put, in : vint)
TERM_PS = {"a": "ai as a âmes âtes èrent", "i": "is is it îmes îtes irent", "u": "us us ut ûmes ûtes urent",
           "in": "ins ins int înmes întes inrent"}
PS_IRREG = {"être": ("f", "u"), "avoir": ("e", "u"), "faire": ("f", "i"), "dire": ("d", "i"), "voir": ("v", "i"),
            "savoir": ("s", "u"), "venir": ("v", "in"), "tenir": ("t", "in"), "prendre": ("pr", "i"),
            "mettre": ("m", "i"), "boire": ("b", "u"), "vivre": ("véc", "u"), "mourir": ("mour", "u"),
            "courir": ("cour", "u"), "connaître": ("conn", "u"), "naître": ("naqu", "i"), "craindre": ("craign", "i"),
            "pouvoir": ("p", "u"), "vouloir": ("voul", "u"), "devoir": ("d", "u"), "croire": ("cr", "u"),
            "lire": ("l", "u"), "écrire": ("écriv", "i"), "conduire": ("conduis", "i"),
            "construire": ("construis", "i"), "cuire": ("cuis", "i"), "recevoir": ("reç", "u"), "asseoir": ("ass", "i"),
            "falloir": ("fall", "u"), "pleuvoir": ("pl", "u"), "plaire": ("pl", "u"), "coudre": ("cous", "i"),
            "rire": ("r", "i"), "ouvrir": ("ouvr", "i"), "couvrir": ("couvr", "i"), "souffrir": ("souffr", "i"),
            "offrir": ("offr", "i"), "sentir": ("sent", "i"), "partir": ("part", "i"), "sortir": ("sort", "i"),
            "dormir": ("dorm", "i"), "mentir": ("ment", "i"), "servir": ("serv", "i"), "suivre": ("suiv", "i"),
            "battre": ("batt", "i"), "taire": ("t", "u"), "paraître": ("par", "u"), "valoir": ("val", "u")}


def passe_simple(inf, p):
    """Passé simple, surtout pour reconnaître les récits : il mangea, ils partirent, elle fut."""
    base, pre = _base(inf)
    if base in PS_IRREG:
        rad, serie = PS_IRREG[base]
        return pre + rad + TERM_PS[serie].split()[p]
    if inf.endswith("er"):               # aller compris : il alla
        term = TERM_PS["a"].split()[p]
        return _er_dur(inf[:-2], term) + term
    if inf.endswith("oir"):
        return inf[:-3] + TERM_PS["u"].split()[p]
    if inf.endswith("ir"):
        return inf[:-2] + TERM_PS["i"].split()[p]
    return inf[:-2] + TERM_PS["i"].split()[p]   # rendre -> rendit


SIMPLES = {"présent": present, "imparfait": imparfait, "futur": futur, "conditionnel": conditionnel,
           "subjonctif": subjonctif, "passé simple": passe_simple}
COMPOSES = {"passé composé": "présent", "plus-que-parfait": "imparfait", "futur antérieur": "futur",
            "conditionnel passé": "conditionnel", "subjonctif passé": "subjonctif"}


def conjuguer(inf, temps, p, genre="m", pronominal=False):
    """Forme conjuguée sans le sujet : conjuguer('aller', 'passé composé', 0) -> 'suis allé'."""
    if temps in SIMPLES:
        return SIMPLES[temps](inf, p)
    aux = auxiliaire(inf, pronominal)
    pp = participe(inf)
    if aux == "être":
        pp = accord(pp, genre, "p" if p >= 3 else "s")
    return SIMPLES[COMPOSES[temps]](aux, p) + " " + pp
