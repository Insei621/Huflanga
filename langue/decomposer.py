"""Décomposer une phrase de la langue en réglages de l'onglet Construire (l'inverse du constructeur).

  python -m langue.decomposer "hi ǃ lermite KOwe-ka mami-fa losi SUje-pa-ni-wi"

On réutilise l'analyse de la relecture (inverse.py) : propositions, groupes nominaux, trames du
verbe. Chaque élément est rangé dans la case qui l'aurait produit : sujet, moment, lieu, objet,
négation, verbe (référence et action sur la frise, aspect, source, mode, particule), propositions
enchâssées. Ce que le constructeur ne sait pas encore faire est signalé dans les notes.
"""
import json
import sys

try:
    from langue import inverse as inv
except ImportError:
    import inverse as inv

# trame A : consonne -> (référence : 0 passé, 1 présent, 2 futur ; action : 0 avant, 1 pile, 2 après)
FRISE = {"p": (0, 1), "t": (1, 1), "k": (2, 1), "f": (0, 0), "s": (1, 0), "x": (2, 0),
         "m": (0, 2), "n": (1, 2), "ŋ": (2, 2)}
# trame C -> bouton « Qui fait l'action ? » (les valeurs absentes du constructeur sont rapprochées)
PERSONNE = {"pa": "pa", "ta": "ta", "pi": "pi", "po": "po", "ti": "ti", "sa": "sa", "ki": "ki", "xi": "xi",
            "ku": "ku", "pe": "pi", "te": "ti", "si": "sa", "na": "na", "ne": "ni", "ni": "ni", "ke": "ki", "ŋi": "xi", None: None, "ka": None,
            "xa": None, "ŋa": None}
PRONOM_FR = {"ripa": "moi", "ruta": "toi", "raka": "lui", "rexa": "elle", "roŋa": "ça", "ripi": "nous",
             "ripo": "nous", "ripe": "nous", "ruti": "vous", "rute": "vous", "rusa": "vous", "runa": "toi (mépris)", "rune": "vous (mépris)", "runi": "vous (mépris)",
             "raki": "eux",
             "rake": "eux", "rexi": "elles", "rexe": "elles", "roŋi": "elles", "roŋe": "elles", "raku": "on"}
POSS_PRONOMS = {"ripa", "ruta", "raka", "rexa", "ripi", "ruti", "raki"}
SORTES = {"quand": "quand", "que": "que", "parce que": "parce", "pour": "pour"}
ROLES_LIEU = set("pftsmnkxŋj")


def nom_vide():
    return {"mot": "", "nb": "a", "un": False, "poss": "", "epi": "", "propre": False, "nom": "", "cat": "lama"}


def prop_vide():
    return {"type": "", "pers": "pa", "insiste": False, "pro3": "raka", "sujet": nom_vide(), "temps": nom_vide(),
            "lieu": {**nom_vide(), "role": "p"}, "objet": nom_vide(), "neg": "", "adv": "", "verbe": "",
            "ref": 1, "ant": 1, "asp": "a", "evid": "w", "mode": "a", "part": "", "tempsMode": "nom",
            "objetMode": "nom", "causeMode": "", "sub": {}, "ferme": False}


class Decomposeur:
    def __init__(self):
        self.notes = []
        self.fr = inv.Francais()

    def noter(self, txt):
        if txt not in self.notes:
            self.notes.append(txt)

    # ---------------------------------------------------------------- groupe nominal -> case
    def nom(self, g, P):
        n = nom_vide()
        if g.get("propre"):
            n.update(propre=True, nom=g["propre"], cat=g.get("cat") or "lama")
            return n
        m = g["m"]
        if m["type"] == "pronom":
            n["mot"] = PRONOM_FR.get(m["base"], "lui")
            return n
        mot, _, reste = inv.gn_simple(g)
        n["mot"] = mot
        n["nb"] = g.get("nombre") or "a"
        for k, x in reste:
            if k == "nombre":
                if x["val"] == "1":
                    n["un"] = True
                else:
                    self.noter(f"le nombre {x['val']} n'existe pas encore dans le constructeur")
            elif k == "nue" and x["info"]["classe"] == "qualité" and not n["epi"]:
                n["epi"] = x["info"]["fr"]
            elif k == "nue":
                self.noter(f"précision « {x['info']['fr']} » devant « {mot} » non reprise")
            elif k == "rel":
                n["rel"] = True
                n["_rel"] = self.prop(x, "rel")
        pg = g.get("possesseur")
        if pg is not None:
            if pg.get("m") and pg["m"]["type"] == "pronom" and pg["m"]["base"] in POSS_PRONOMS:
                n["poss"] = pg["m"]["base"]
            else:
                n["poss"] = "NOM"
                n["possNom"] = self.nom(pg, P)
        if g.get("rang"):
            self.noter(f"le rang « {g['rang']} » n'existe pas encore dans le constructeur")
        return n

    def placer(self, P, cle, g, role=None):
        n = self.nom(g, P)
        if n.pop("rel", False):
            n["rel"] = True
            P["sub"]["rel_" + cle] = n.pop("_rel")
        if role:
            n["role"] = role
        P[cle] = n

    # ---------------------------------------------------------------- proposition -> cases
    def prop(self, p, sorte=None):
        P = prop_vide()
        v = p.get("verbe")
        groupes = inv.grouper(p["items"], v)
        adverbes = [g["m"] for g in groupes if g["g"] == "adv" and g.get("m")]
        lieu_pris = False
        for g in groupes:
            if g["g"] == "np":
                role = g.get("role")
                if role == "w":
                    if g.get("m") and g["m"]["type"] == "pronom":
                        P["insiste"] = True
                        if g["m"]["base"] in ("raka", "rexa", "roŋa"):
                            P["pro3"] = g["m"]["base"]
                    else:
                        P["pers"] = "NOM"
                        self.placer(P, "sujet", g)
                elif role == "l":
                    self.placer(P, "objet", g)
                elif role == "t" and P["temps"]["mot"] == "" and g.get("m") \
                        and g["m"].get("info", {}).get("fr") in inv.NOMS_TEMPS | inv.TEMPS_NUS:
                    self.placer(P, "temps", g)
                elif role in ROLES_LIEU and not lieu_pris:
                    self.placer(P, "lieu", g, role)
                    lieu_pris = True
                else:
                    self.noter(f"un deuxième complément de lieu ou un rôle -{role} n'a pas de case : non repris")
            elif g["g"] == "sub":
                s = g["p"]
                cle = SORTES.get(s.get("sorte"))
                if cle == "quand":
                    P["tempsMode"] = "quand"
                elif cle == "que":
                    P["objetMode"] = "que"
                elif cle in ("parce", "pour"):
                    P["causeMode"] = cle
                else:
                    self.noter(f"proposition « {s.get('sorte')} » non reprise")
                    continue
                P["sub"][cle] = self.prop(s, cle)
            elif g["g"] == "neg":
                P["neg"] = g["val"]
        if v is None:
            self.noter("proposition sans verbe : il faut en choisir un")
            return P
        # verbe : composé (précision + verbe, particules) et adverbe restant
        inf, pron, attribut, parts, n_mods = self.fr.verbe_fr(v, p["parts"], adverbes)
        P["verbe"] = attribut if isinstance(attribut, str) else (inv.RACINES[attribut[1]]["fr"]
                                                                  if isinstance(attribut, tuple) else inf)
        reste = adverbes[: len(adverbes) - n_mods] if n_mods else adverbes
        if reste:
            P["adv"] = reste[0]["info"]["fr"]
        if parts:
            P["part"] = parts[0]
        if p["parts"] and not parts and inf != v["info"]["fr"]:
            pass    # la particule fait partie du composé (enseigner = apprendre + ǁa)
        C = v.get("C")
        if P["pers"] != "NOM":
            P["pers"] = PERSONNE.get(C, "pa")
        ref, ant = FRISE[v["A"][0]]
        P.update(ref=ref, ant=ant, asp=v["A"][1], evid=v["B"][0], mode=v["B"][1])
        return P


def decomposer(texte):
    """Phrase dans la langue -> (réglages de l'onglet Construire, notes)."""
    mots = inv.analyser(texte)
    a = inv.Analyse(mots)
    d = Decomposeur()
    parts, props = a.phrase()
    if a.i < len(mots):
        d.noter("plusieurs phrases : seule la première est reprise")
    props = [p for p in props if p["items"] or p["verbe"] is not None]
    # « ʘ wutin malu, mawa-pa » : la cause (ou « quand… ») précède la virgule, sans verbe à elle
    fusion = []
    for p in props:
        if fusion and fusion[-1]["verbe"] is None and "ho" not in parts \
                and all(it["k"] == "sub" for it in fusion[-1]["items"]):
            p = {**p, "items": fusion.pop()["items"] + p["items"]}
        fusion.append(p)
    props = fusion
    if not props:
        return prop_vide(), ["phrase vide ou illisible"]
    if "ho" in parts:
        d.noter("le topique (ho) n'existe pas encore dans le constructeur : le mot mis en avant reprend "
                "sa place normale (« le livre, mon père l'a écrit » -> « mon père a écrit le livre »)")
        if len(props) > 1 and props[0]["verbe"] is None:
            props = [{**props[1], "items": props[0]["items"] + props[1]["items"]}] + props[2:]
    # « si … , … » : la première proposition au mode hypothétique, suivie d'une virgule
    si = None
    if len(props) >= 2 and props[0]["verbe"] is not None and props[0]["verbe"]["B"][1] == "e" \
            and props[1].get("lien") == ",":
        si, props = props[0], props[1:]
    if len(props) > 1:
        d.noter("plusieurs propositions reliées (tapi, kunu…) : seule la première est reprise")
    P = d.prop(props[0])
    for x in parts:
        if x in ("ha", "he", "hi"):
            P["type"] = x
    if si is not None:
        P["tempsMode"] = "si"
        P["sub"]["si"] = d.prop(si, "si")
    return P, d.notes


def main():
    texte = " ".join(sys.argv[1:]) or input("Phrase dans la langue : ")
    etat, notes = decomposer(texte)
    print(json.dumps(etat, ensure_ascii=False, indent=1))
    for n in notes:
        print("! " + n)


if __name__ == "__main__":
    main()
