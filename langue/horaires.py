"""Heures, jours et dates : du français vers la langue, sans analyse grammaticale.

Règles (le nombre APRÈS le nom donne le rang, comme pour les mois) :
  jour de la semaine   un composé par jour       lundi = travail+jour (voir composes.csv)
  mois                 wuji-ta 1..12
  date                 wuji-ta 10 piti-ta 2     le 2 octobre
  année                wuna-ta 1872
  heure                tome-ta 8 pupi TOme-ta 45
  matin, soir          june-ta, luwa-ta
"""
import re

JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre",
        "novembre", "décembre"]

_UNITES = r"(?:une?|deux|trois|quatre|cinq|six|sept|huit|neuf)"
_DIZAINE = r"(?:dix(?:-(?:sept|huit|neuf))?|onze|douze|treize|quatorze|quinze|seize)"
_NB = (rf"(?:\d{{1,2}}|(?:vingt|trente|quarante|cinquante)(?:(?:-| )(?:et(?:-| ))?{_UNITES})?|{_DIZAINE}|{_UNITES}"
       r"|zéro)")
_MOMENT = r"(?:du matin|du soir|de l['’]après-midi|de la nuit|matin|soir)"
_HEURE = (rf"(?:(?P<h>{_NB})\s*(?:heures?|h)(?![\w'’])(?:\s*(?P<m>et quart|et demie?|moins le quart|moins {_NB}|"
          rf"{_NB})(?:\s*minutes?)?(?![\w-]))?|(?P<fixe>midi|minuit)(?:\s+(?P<mf>et quart|et demie?))?)"
          rf"(?:\s+précises?(?![\w-]))?(?:\s+(?P<mom>{_MOMENT})(?![\w-]))?")
_J = "|".join(JOURS)
_M = "|".join(MOIS)
_DATE = (rf"(?:(?:(?:le|ce)\s+)?(?P<jour>{_J})(?![\w-])(?:\s+(?P<part>matin|soir|après-midi)(?![\w-]))?"
         rf"(?:\s+(?P<q1>\d{{1,2}}|1er)\s+(?P<mois1>{_M})(?![\w-])(?:\s+(?P<an1>\d{{4}}))?)?"
         rf"|(?:le\s+)?(?<![\w-])(?P<q2>\d{{1,2}}|1er|premier)\s+(?P<mois2>{_M})(?![\w-])(?:\s+(?P<an2>\d{{4}}))?"
         rf"|en\s+(?P<mois3>{_M})(?![\w-])(?:\s+(?P<an3>\d{{4}}))?"
         r"|en\s+(?P<an4>1\d{3}|20\d{2})(?![\w-]))")
HEURE_RE = re.compile(rf"(?P<prep>(?<![\w-])(?:à|vers)\s+)?(?<![\w-]){_HEURE}", re.I)
DATE_RE = re.compile(rf"(?<![\w-]){_DATE}", re.I)
# « avant huit heures », « depuis lundi » : la préposition porte un autre sens, on ne détache rien
AVANT_INTERDIT = re.compile(r"(?:\b(?:avant|après|depuis|jusqu['’]à|jusqu['’]au|de|d['’]|des|pour|entre|que|chaque|"
                            r"tous les|chez|sur|dans|par)\s*)$", re.I)
PARTICIPE_RE = re.compile(r"^(Quitté|Arrivé|Embarqué|Débarqué|Parti|Reparti)\b(?=\s+(?:de |d['’]|à |au |en |sur )?"
                          r"[A-ZÉ]|\s*[,.]|\s+(?:de|à|au|sur)\b|\s*$)")
SUJET_ON = {"quitté": "On a quitté", "arrivé": "On est arrivé", "embarqué": "On a embarqué",
            "débarqué": "On a débarqué", "parti": "On est parti", "reparti": "On est reparti"}
ETAT_RE = re.compile(r"^(?:il (?:est|était|sera)|on est|on était|nous sommes|nous étions|c['’]est|c['’]était)\s+"
                     r"(.+?)\s*([.!?…]*)$", re.I)


def _nombre(txt, lire):
    return int(txt) if txt.isdigit() else 1 if txt.lower() in ("1er", "premier", "une", "un") else lire(txt)


def _heure(g, lire):
    """Groupes de HEURE_RE -> liste de (nom, rang ou None)."""
    out = []
    mins = (g["m"] or g["mf"] or "").lower()
    if g["fixe"]:
        out.append((g["fixe"].lower(), None))
    h = None if g["fixe"] else _nombre(g["h"], lire)
    m = None
    if mins:
        if mins.startswith("et quart"):
            m = 15
        elif mins.startswith("et demi"):
            m = 30
        elif mins.startswith("moins"):
            reste = mins[6:]
            m = 60 - (15 if reste == "le quart" else _nombre(reste, lire))
            h = h - 1 if h else 23
        else:
            m = _nombre(mins, lire)
    if h is not None:
        out.append(("heure", h))
    if m is not None:
        out.append(("minute", m))
    mom = (g["mom"] or "").lower()
    if mom:
        out.append((next(x for x in ("matin", "après-midi", "soir", "nuit") if x in mom), None))
    return out


def _date(g, lire):
    out = []
    if g["jour"]:
        out.append((g["jour"].lower(), None))
    mois = g["mois1"] or g["mois2"] or g["mois3"]
    if mois:
        out.append(("mois", MOIS.index(mois.lower()) + 1))
    quantieme = g["q1"] or g["q2"]
    if quantieme:
        out.append(("jour", _nombre(quantieme, lire)))
    an = g["an1"] or g["an2"] or g["an3"] or g["an4"]
    if an:
        out.append(("année", int(an)))
    if g["part"]:
        out.append((g["part"].lower(), None))
    return out


def _complet(segment, lire):
    """Le segment entier est-il une expression de temps ? -> éléments, sinon None."""
    s = segment.strip()
    elements = []
    if m := re.fullmatch(r"(demain|hier)\s+(matin|soir)", s, re.I):
        return [(m[1].lower(), None), (m[2].lower(), None)]
    while s:
        for motif, lecture in ((DATE_RE, _date), (HEURE_RE, _heure)):
            m = motif.match(s)
            if m:
                elements += lecture(m.groupdict(), lire)
                s = s[m.end():].strip()
                break
        else:
            reste = re.match(rf"({_MOMENT}|dans la (?:matinée|soirée))(?![\w-])", s, re.I)
            if not reste or not elements:
                return None
            mot = reste[1].lower()
            elements.append(("matin" if "mati" in mot else "soir" if "soir" in mot else
                             "nuit" if "nuit" in mot else "après-midi", None))
            s = s[reste.end():].strip()
    return elements or None


def _en_ligne(segment, lire):
    """Détache les compléments de temps placés dans un segment. -> (reste, éléments)."""
    elements, s = [], segment
    for motif, lecture, genre in ((HEURE_RE, _heure, "heure"), (DATE_RE, _date, "date")):
        pos = 0
        while m := motif.search(s, pos):
            pos = m.end()
            g = m.groupdict()
            avant, apres = s[:m.start()], s[m.end():]
            if AVANT_INTERDIT.search(avant) or re.match(r"\s+(?:de |d['’]|plus |après|avant)", apres):
                continue
            if genre == "heure":
                # sans « à », seulement si c'est sans ambiguïté un moment (et pas une durée)
                if not (g["prep"] or g["mom"]):
                    continue
            elif g["jour"] and not (g["q1"] or g["part"]):
                # « le lundi » peut être sujet ou objet : laissé à l'analyse de la phrase
                if m.group(0).lower().startswith(("le ", "ce ")) or not avant.strip() \
                        or re.match(r"\s+(?:est|était|sera)\b", apres):
                    continue
            elements += lecture(g, lire)
            s = (avant.rstrip() + " " + apres.lstrip()).strip() if apres.strip()[:1] not in ".,!?" \
                else avant.rstrip() + apres.lstrip()
            pos = 0
    return s, elements


def extraire(phrase, lire):
    """-> (français restant, éléments de temps, True si la phrase dit quelle heure ou quel jour on est).

    « lire » transforme un nombre écrit en lettres en entier.
    """
    phrase = phrase.strip()
    if m := ETAT_RE.match(phrase):
        el = _complet(m[1], lire)
        if el:
            return "", el, True
    corps = phrase.rstrip(" .!?…")
    fin = phrase[len(corps):].strip()
    gardes, elements = [], []
    for segment in re.split(r"\s*,\s*", corps):
        el = _complet(segment, lire)
        if el is None:
            segment, el = _en_ligne(segment, lire)
        else:
            segment = ""
        elements += el
        if segment.strip():
            gardes.append(segment.strip())
    if not elements:
        return phrase, [], False
    reste = re.sub(r"^(?:et|puis)\s+", "", ", ".join(gardes), flags=re.I)
    if reste:
        reste = PARTICIPE_RE.sub(lambda m: SUJET_ON[m[1].lower()], reste[0].upper() + reste[1:])
        reste += fin or "."
    return reste, elements, False


def ecrire(elements, nom, nombre, trame="ta"):
    """Éléments -> mots de la langue. « nom(mot, trame) » et « nombre(n) » viennent du traducteur."""
    mots = []
    for quoi, rang in elements:
        mots += nom(quoi, trame)
        if rang is not None:
            mots.append(nombre(rang))
    return mots
