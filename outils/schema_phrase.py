"""Dessine wiki/images/ordre-de-la-phrase.svg : l'ordre complet de la phrase, case par case, avec les trames.

  python outils/schema_phrase.py

Un seul schéma : la bande de la phrase (chaque case, sa trame, un exemple aligné), puis deux zooms,
le groupe nominal et le verbe. Les couleurs sont celles de l'analyse surlignée de l'interface.
"""
import html
import os

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape

COUL = {"phrase": "#495057", "sub": "#6c757d", "sujet": "#2f6fe0", "temps": "#d6336c", "lieu": "#8a4dea",
        "objet": "#e0561b", "neg": "#c92a2a", "adv": "#a8571c", "verbe": "#1f9d55", "nom": "#0b8fa3"}

# la bande : (fonction, titre, trame, exemple (lignes), facultatif ?)
BANDE = [
    ("phrase", "Type", "h + voyelle", ["ha"], True),
    ("sub", "Subordonnée", "ʘ … malu, nipa-ta ou -we", ["ʘ wutin", "malu ,"], True),
    ("sujet", "Sujet", "nom -w", ["ripa-ka", "wili-wa"], True),
    ("temps", "Moment", "nom -t", ["nowa-ta"], True),
    ("lieu", "Lieu", "nom -p -f -m -t -s …", ["mami-pa"], True),
    ("objet", "Objet", "nom -l", ["wiwa", "TIju-la"], True),
    ("sub", "But", "ʘ … miki", ["—"], True),
    ("neg", "Négation", "ʔ + voyelle", ["ʔa"], True),
    ("adv", "Manière", "qualité nue", ["losi"], True),
    ("verbe", "VERBE", "racine + C + A + B", ["KAkin-ka-wo"], False),
    ("verbe", "Particule", "ǀ… phase, ǁ… valence", ["ǀa"], True),
]
GLOSE = ["question", "parce qu'il pleut", "mon frère", "demain", "dans la maison", "le fruit rouge", "",
         "pas", "vite", "pourra manger", "se mettre à"]
FRANCAIS = ("Est-ce que, parce qu'il pleut, mon frère ne pourra pas se mettre à manger vite "
            "le fruit rouge demain dans la maison ?")

NOM = [  # zoom sur le groupe nominal : (titre, contenu, exemple)
    ("Possesseur", "nom ou pronom -ka", "ripa-ka"),
    ("Relative", "ʘ + proposition", "ʘ maka-pa-pi"),
    ("Épithète", "qualité nue", "wiwa"),
    ("Nombre", "chiffres voisés", "ve"),
    ("NOM", "racine + rôle + nombre", "TIju-la"),
]
VERBE = [  # zoom sur le verbe
    ("Précision", "adverbe, composé", "losi"),
    ("RACINE", "2 syllabes", "KAki"),
    ("C · personne", "-n il, -pa je, -ta tu…", "-n"),
    ("A · temps", "consonne : référence × action ; voyelle : aspect", "-ka"),
    ("B · mode", "source w l j, mode a e i o u", "-wo"),
    ("Particule", "ǀ phase, ǁ valence", "ǀa"),
]

W = 1240
POLICE = "system-ui, 'Segoe UI', 'Noto Sans', sans-serif"
MONO = "'Segoe UI', 'Noto Sans', 'DejaVu Sans', system-ui, sans-serif"   # dessine bien ʘ ǀ ǁ ʔ ŋ


def texte(x, y, t, taille=14, poids=400, coul="#191919", ancre="middle", mono=False, italique=False):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{taille}" font-weight="{poids}" fill="{coul}" '
            f'text-anchor="{ancre}" font-family="{MONO if mono else POLICE}"'
            f'{" font-style=" + chr(34) + "italic" + chr(34) if italique else ""}>{E(t)}</text>')


def bande(y0):
    out = []
    n = len(BANDE)
    marge, gap = 20, 6
    largeurs = [1.35 if b[1] == "VERBE" else 1.0 for b in BANDE]
    unite = (W - 2 * marge - gap * (n - 1)) / sum(largeurs)
    x = marge
    centres = []
    for (f, titre, trame, ex, facult), lw, glose in zip(BANDE, largeurs, GLOSE):
        w = unite * lw
        c = COUL[f]
        verbe = titre == "VERBE"
        out.append(f'<rect x="{x:.1f}" y="{y0}" width="{w:.1f}" height="150" rx="10" fill="{c}" '
                   f'fill-opacity="{0.16 if verbe else 0.08}" stroke="{c}" stroke-width="{2.5 if verbe else 1.5}"'
                   f'{"" if not facult else " stroke-dasharray=" + chr(34) + "5 4" + chr(34)}/>')
        out.append(f'<rect x="{x:.1f}" y="{y0}" width="{w:.1f}" height="6" rx="3" fill="{c}"/>')
        cx = x + w / 2
        out.append(texte(cx, y0 + 28, titre, 13.5, 700, c))
        # la trame peut être longue : on la coupe sur « / » ou « + »
        lignes_trame = [trame] if len(trame) <= 14 else _couper(trame, 14)
        for k, l in enumerate(lignes_trame):
            out.append(texte(cx, y0 + 48 + 15 * k, l, 11.5, 400, "#555555", mono=True))
        for k, l in enumerate(ex):
            out.append(texte(cx, y0 + 100 + 18 * k, l, 14.5, 700, "#191919", mono=True))
        out.append(texte(cx, y0 + 172, glose, 12, 400, "#666666", italique=True))
        centres.append(cx)
        x += w + gap
    # flèche de lecture
    out.append(f'<line x1="{marge}" y1="{y0 - 14}" x2="{W - marge - 10}" y2="{y0 - 14}" stroke="#999" stroke-width="1.5" '
               f'marker-end="url(#fl)"/>')
    out.append(texte(marge, y0 - 22, "ordre de la phrase : ce qui précise vient avant, le verbe ferme", 12.5, 600,
                     "#666666", ancre="start"))
    return "".join(out)


def _couper(t, n):
    mots, lignes, cur = t.split(" "), [], ""
    for m in mots:
        if cur and len(cur) + 1 + len(m) > n:
            lignes.append(cur)
            cur = m
        else:
            cur = (cur + " " + m).strip()
    return lignes + ([cur] if cur else [])


def zoom(x0, y0, w, titre, cases, coul, note):
    out = [f'<rect x="{x0}" y="{y0}" width="{w}" height="190" rx="12" fill="#f6f7f9" stroke="#e3e5ea"/>',
           texte(x0 + 16, y0 + 26, titre, 15, 700, "#191919", ancre="start")]
    n, gap = len(cases), 6
    larg = (w - 32 - gap * (n - 1)) / n
    x = x0 + 16
    for t, contenu, ex in cases:
        fort = t.isupper()
        out.append(f'<rect x="{x:.1f}" y="{y0 + 40}" width="{larg:.1f}" height="112" rx="8" fill="#ffffff" '
                   f'stroke="{coul}" stroke-width="{2.5 if fort else 1.2}"/>')
        cx = x + larg / 2
        out.append(texte(cx, y0 + 60, t, 12.5, 700, coul))
        for k, l in enumerate(_couper(contenu, 15)[:3]):
            out.append(texte(cx, y0 + 78 + 13 * k, l, 10.5, 400, "#555555"))
        out.append(texte(cx, y0 + 138, ex, 14, 700, "#191919", mono=True))
        x += larg + gap
    out.append(texte(x0 + 16, y0 + 176, note, 11.5, 400, "#666666", ancre="start", italique=True))
    return "".join(out)


def svg():
    H = 690
    corps = [
        f'<rect width="{W}" height="{H}" rx="16" fill="#ffffff"/>',
        '<defs><marker id="fl" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">'
        '<path d="M0,0 L10,5 L0,10 z" fill="#999"/></marker></defs>',
        texte(20, 34, "L'ordre de la phrase", 22, 800, "#191919", ancre="start"),
        texte(W - 20, 34, "cadre plein = obligatoire · pointillé = facultatif", 12, 400, "#666666", ancre="end"),
        bande(78),
        texte(W / 2, 290, f"« {FRANCAIS} »", 14, 600, "#191919"),
        zoom(20, 318, 590, "Dans un groupe nominal", NOM, COUL["nom"],
             "le mot qui suit une épithète ou une relative prend l'accent (TIju)"),
        zoom(630, 318, 590, "Dans le verbe", VERBE, COUL["verbe"],
             "trames A et B omises = présent, constaté, réel ; -n = il, elle, ça"),
        texte(20, 545, "Trame du nom : la consonne donne le rôle, la voyelle le nombre", 14, 700, "#191919",
              ancre="start"),
    ]
    roles = [("w", "sujet", "sujet"), ("l", "objet", "objet"), ("t", "sur, à, moment", "temps"),
             ("p f m", "dans · vers · hors de", "lieu"), ("s x n ŋ", "vers · chez · depuis", "lieu"),
             ("k", "possesseur, chez", "nom"), ("j", "avec", "nom")]
    x = 20
    for c, sens, f in roles:
        corps.append(f'<rect x="{x}" y="560" width="160" height="44" rx="8" fill="{COUL[f]}" fill-opacity=".09" '
                     f'stroke="{COUL[f]}"/>')
        corps.append(texte(x + 80, 578, "-" + c.replace(" ", " -"), 13, 700, COUL[f], mono=True))
        corps.append(texte(x + 80, 595, sens, 11, 400, "#555555"))
        x += 172
    nombres = "voyelle : -a un · -e deux (duel) · -i plusieurs · -o non comptable · -u en général"
    corps.append(texte(20, 632, nombres, 13, 400, "#333333", ancre="start", mono=False))
    corps.append(texte(20, 660, "Exemple : tiju-la = le fruit (objet, un) · tiju-le = les deux fruits · "
                                "mami-fa = vers l'intérieur de la maison · ripa-ka = de moi, mon", 12, 400,
                       "#666666", ancre="start"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" aria-label="Ordre de la phrase en Huflanga, avec les trames">'
            f'<title>L\'ordre de la phrase en Huflanga</title>{"".join(corps)}</svg>\n')


if __name__ == "__main__":
    dossier = os.path.join(RACINE, "wiki", "images")
    os.makedirs(dossier, exist_ok=True)
    chemin = os.path.join(dossier, "ordre-de-la-phrase.svg")
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(svg())
    print("ok : wiki/images/ordre-de-la-phrase.svg")
