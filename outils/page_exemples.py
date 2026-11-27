"""Construit web/exemples.html : toutes les formulations de la langue, chacune avec sa traduction française.

  python outils/page_exemples.py

Les traductions françaises viennent de la relecture (langue/inverse.py) : la page reste donc
d'accord avec le traducteur, et se régénère quand le lexique ou la grammaire changent.
Les explications de nuance (colonne « sens ») sont écrites à la main.
"""
import html
import os
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from langue import inverse  # noqa: E402
from langue.lexique import api  # noqa: E402

for _n in ("Pierre", "Mathieu"):   # graphie d'origine des noms des exemples, pour la relecture
    api(_n)

E = html.escape


def fr(texte):
    """Phrase dans la langue -> français (relecture)."""
    return inverse.traduire(texte)[0]


# ---------------------------------------------------------------- petits dessins
REF_X = {0: 28, 1: 80, 2: 132}          # passé, présent, futur
ANT_DX = {0: -16, 1: 0, 2: 16}          # avant, pile, après
ASPECT_PICT = {"a": "", "i": "●", "e": "━━", "o": "●→", "u": "· · ·"}


def frise(ref, ant):
    """Mini-frise : maintenant (trait), référence (▼), action (point)."""
    x_ref, x_act = REF_X[ref], REF_X[ref] + ANT_DX[ant]
    fleche = (f'<line x1="{min(x_ref, x_act)}" y1="20" x2="{max(x_ref, x_act)}" y2="20" class="fl"/>'
              if ant != 1 else "")
    return (f'<svg class="frise" viewBox="0 0 160 34" role="img" aria-label="frise">'
            f'<line x1="6" y1="20" x2="154" y2="20" class="axe"/>'
            f'<line x1="80" y1="13" x2="80" y2="27" class="maint"/>'
            f'<text x="80" y="33" class="lb">maintenant</text>{fleche}'
            f'<path d="M{x_ref - 5} 4 L{x_ref + 5} 4 L{x_ref} 11 Z" class="ref"/>'
            f'<circle cx="{x_act}" cy="20" r="5" class="act"/></svg>')


# ---------------------------------------------------------------- données
A_CONS = [["p", "t", "k"], ["f", "s", "x"], ["m", "n", "ŋ"]]     # [antériorité][temps]
TEMPS = ["passé", "présent", "futur"]
ANT = ["pile sur la référence", "avant la référence", "après la référence"]
ANT_IDX = [1, 0, 2]                                               # ligne de la grille -> position sur la frise
ASPECTS = [("a", "neutre", "sans préciser comment l'action se déroule"),
           ("i", "perfectif", "l'action vue comme un tout, d'un bloc (le français ne le marque qu'au passé simple)"),
           ("e", "en cours", "on est au milieu de l'action"),
           ("o", "accompli", "l'action est finie, son résultat est là"),
           ("u", "habituel", "l'action se répète, c'est une habitude")]
CADRES = {  # consonne -> phrase pour sentir le cadre
    "p": "On parle d'un moment passé, et l'action a lieu à ce moment-là.",
    "t": "On parle de maintenant, et l'action a lieu maintenant.",
    "k": "On parle d'un moment futur, et l'action a lieu à ce moment-là.",
    "f": "On parle d'un moment passé, et l'action avait déjà eu lieu avant (plus-que-parfait).",
    "s": "On parle de maintenant, et l'action a eu lieu avant : c'est fait.",
    "x": "On parle d'un moment futur, et l'action aura eu lieu avant (futur antérieur).",
    "m": "On parle d'un moment passé, et l'action venait ensuite : le futur vu depuis le passé.",
    "n": "On parle de maintenant, et l'action vient ensuite : le futur proche.",
    "ŋ": "On parle d'un moment futur, et l'action viendra encore après.",
}
EVID = [("w", "constaté", "je l'ai vu, je le sais"), ("l", "ouï-dire", "on me l'a dit"),
        ("j", "déduit", "je le déduis d'indices")]
MODES = [("a", "réel", "ça se passe"), ("e", "hypothétique", "ça se passerait (si…)"),
         ("i", "souhaité", "je voudrais que ça se passe"), ("o", "possible", "ça peut se passer"),
         ("u", "obligatoire", "ça doit se passer")]

# paires et séries où un seul trait change, et le sens avec lui : (titre, explication, [(langue, sens)])
CONTRASTES = [
    ("Imparfait : en cours ou habitude ?",
     "Le français a un seul imparfait pour deux choses différentes ; la langue les sépare.",
     [("tiju-la kaki-pa-pe", "à ce moment-là, j'étais en train de manger"),
      ("tiju-la kaki-pa-pu", "c'était mon habitude, je le faisais souvent")]),
    ("« J'ai mangé » : récit ou résultat ?",
     "Même phrase en français, deux réalités : un événement d'hier, ou un état d'aujourd'hui.",
     [("kufu-ta tiju-la kaki-pa-pi", "récit : hier, ça s'est passé (passé, pile sur la référence)"),
      ("tiju-la kaki-pa-sa", "résultat : maintenant, c'est fait, il n'y a plus de fruit (présent, action avant)")]),
    ("Futur proche ou futur simple ?",
     "-na part de maintenant ; -ka se place dans le futur.",
     [("tiju-la kaki-pa-na", "je suis sur le départ : vu depuis maintenant, ça va arriver"),
      ("tiju-la kaki-pa-ka", "je me place à un moment futur, et ça s'y passe")]),
    ("Avant la référence, ou fini à la référence ?",
     "-fo regarde un moment passé où l'action était déjà derrière ; -po dit qu'à ce moment-là, on venait d'en finir.",
     [("tiju-la kaki-pa-fo", "à ce moment passé, c'était déjà fait"),
      ("tiju-la kaki-pa-po", "à ce moment passé, j'en avais tout juste terminé")]),
    ("Futur du passé ou condition ?",
     "Deux trames différentes que le français confond souvent sous « mangerais ».",
     [("tiju-la kaki-pa-ma", "trame A : à ce moment passé, c'était pour plus tard"),
      ("tiju-la kaki-pa-we", "trame B : seulement si une condition était remplie")]),
    ("D'où vient ce que je dis ?",
     "La source de l'information est dans le verbe : on ne peut pas affirmer sans dire comment on le sait.",
     [("wutin", "je le vois : il pleut"), ("wutin-la", "on me l'a dit"), ("wutin-ja", "je le déduis (le sol est mouillé)")]),
    ("Pouvoir, devoir, vouloir que",
     "Le mode de la trame B remplace les verbes « pouvoir » et « devoir ».",
     [("tika-ta-wo", "c'est possible"), ("tika-ta-wu", "c'est obligatoire"), ("tika-ta-wi", "je le souhaite")]),
    ("Cinq négations",
     "Une seule particule, cinq voyelles : là où le français change de mot.",
     [("ʔa kaki-pa", "pas"), ("ʔe kaki-pa", "pas encore (ça viendra)"), ("ʔo kaki-pa", "plus (avant oui, plus maintenant)"),
      ("ʔu kaki-pa", "jamais"), ("ʔi kaki-pa", "pas du tout")]),
    ("Les phases d'une action",
     "Début, suite, fin, arrêt, reprise : une particule après le verbe.",
     [("kaki-pa ǀa", "début"), ("kaki-pa ǀe", "on continue"), ("kaki-pa ǀi", "on va jusqu'au bout"),
      ("kaki-pa ǀo", "on s'arrête (sans forcément finir)"), ("kaki-pa ǀu", "on reprend")]),
    ("Faire soi-même, faire faire, l'un l'autre",
     "La valence change qui agit.",
     [("towu-la kakin", "il mange le chat (!)"), ("towu-la kakin ǁa", "il fait manger le chat : il le nourrit"),
      ("maka-ki ǁe", "ils se voient l'un l'autre")]),
    ("Qui fait quoi : la trame, pas l'ordre",
     "Le sujet prend -w, l'objet -l : même si on entend mal l'ordre, on sait qui mange qui.",
     [("towu-wa jiti-la kakin", "le chat mange (sujet -w)"), ("jiti-wa towu-la kakin", "le poisson mange (sujet -w)")]),
    ("Un, plusieurs, deux, en général",
     "La voyelle de la trame donne le nombre ; le pluriel « en général » n'existe pas en français.",
     [("tiju-la kaki-pa", "un fruit précis"), ("ve tiju-la kaki-pa", "« un », compté : un fruit"),
      ("tiju-le kaki-pa", "les deux fruits"), ("tiju-li kaki-pa", "plusieurs fruits"),
      ("tiju-lu pipa-pa", "les fruits en général (j'aime les fruits)"), ("lapu-lo nilu-pa", "de l'eau : non comptable")]),
    ("Où ? Neuf cases",
     "La consonne dit le genre d'endroit (dedans, dessus, près) et le mouvement (on y est, on y va, on en vient).",
     [("mami-pa mawa-pa", "dedans, on y est"), ("mami-fa kofi-pa", "dedans, on y va (on entre)"),
      ("mami-ma fisa-pa", "dedans, on en vient (on sort)"), ("puwu-ta suti-pa", "dessus, on y est (assis sur la pierre)"),
      ("puwu-sa tiju-la niku-pa", "dessus, on y va (poser sur la pierre)"), ("ǃ pjɛʁ LAma-ka mawa-pa", "chez, on y est"),
      ("ǃ pjɛʁ LAma-xa muni-pa", "chez, on y va"), ("ǃ pjɛʁ LAma-ŋa tika-pa", "de chez, on en vient")]),
    ("Épithète ou verbe d'état",
     "Une qualité devant le nom le décrit ; avec une trame verbale, elle devient le verbe.",
     [("wiwa TIju-la kaki-pa", "épithète : le fruit rouge (accent sur TI)"),
      ("tiju-wa wiwan", "verbe d'état : le fruit est rouge")]),
    ("« Mon chat » ou « j'ai un chat » ?",
     "Même possesseur en -ka ; c'est le verbe tuki (exister) qui fait « avoir ».",
     [("ripa-ka towu-wa mawan", "mon chat (il dort)"), ("ripa-ka ve towu-wa tukin", "chez moi existe un chat : j'ai un chat")]),
    ("Qui / que dans une relative",
     "La relative se place avant le nom ; la case laissée vide dit si c'est « qui » ou « que ».",
     [("ʘ mawan TOwu-la maka-pa", "le chat qui dort : la relative n'a pas de sujet"),
      ("ʘ maka-pa-pi TOwu-wa mawan", "le chat que j'ai vu : la relative n'a pas d'objet")]),
    ("Le type de phrase s'annonce en tête",
     "Une particule au début : on sait tout de suite comment écouter la suite.",
     [("tiju-la kaki-ta", "affirmation"), ("ha tiju-la kaki-ta", "question"), ("he tiju-la kaki-ta", "ordre"),
      ("hi tiju-la kaki-ta", "exclamation"), ("ho tiju-la, ripa-ka liki-wa kakin", "topique : quant au fruit…")]),
]

PERSONNES = [("pa", "je"), ("ta", "tu"), (None, "il, elle, ça (-n)"), ("pi", "nous (sans toi)"), ("po", "nous (avec toi)"),
             ("ti", "vous"), ("sa", "vous (politesse)"), ("ki", "ils"), ("xi", "elles"), ("ku", "on"),
             ("pe", "nous deux"), ("ke", "eux deux")]
PHRASES = [
    ("Quand…", "ʘ noko-pa nipa-ta tiju-la kaki-pa", "proposition + nipa-ta (« au temps où »), en tête"),
    ("Si…", "tika-ta-ka-we, soku-pa-ka", "pas de mot : le verbe de la condition prend -we"),
    ("Que… (complétive)", "rexa-wa ripa-sa ʘ nowa-ta wutin-ma pali-la talun-pi", "proposition + pali-la, à la place de l'objet"),
    ("Parce que…", "ʘ wutin malu, mawa-pa", "proposition + malu, la cause en premier"),
    ("Pour… (but)", "ŋomu-sa ʘ mese-lo fula-pa miki muni-pa", "proposition + miki, juste avant le verbe"),
    ("Relative", "ʘ woni-pa-pi SApa-la maka-pa", "avant le nom, qui prend l'accent"),
    ("Comparatif", "ripa-ka wili-wa ripa-na tupun", "le terme comparé prend -n (« depuis »), comme le japonais より"),
    ("Superlatif", "ha potu-wa tupu ve TIju-la kakin-pi", "qualité + 1 : le numéro un"),
    ("Nombre", "du-ge di-ga vi tiju-li", "chiffres voisés + puissances : 427 fruits"),
    ("Nom propre", "ǃ matjø LAma-wa ǃ ʂâŋxàɪ LOmu-sa munin", "ǃ + nom en API + mot de catégorie"),
    ("Passif → topique", "ho teke-la, ripa-ka liki-wa suwun-pi", "pas de passif : l'objet passe en tête avec ho"),
    ("Avoir", "ripa-ka ve towu-wa tukin", "possesseur -ka + tuki (exister)"),
]


# ---------------------------------------------------------------- page
def carte_exemple(langue, sens=""):
    return (f'<div class="ex"><div class="lc">{E(langue)}</div><div class="fr">{E(fr(langue))}</div>'
            + (f'<div class="sens">{E(sens)}</div>' if sens else "") + "</div>")


def section_trame_a():
    out = ['<section id="temps"><h2>Le temps : trame A</h2>',
           '<p class="intro">Trois moments : <b>maintenant</b> (le trait), la <b>référence</b> — le moment dont on '
           'parle (▼) — et l\'<b>action</b> (●). Le lieu de la consonne place la référence (lèvres = passé, avant de '
           'la langue = présent, arrière = futur) ; son mode place l\'action par rapport à elle (occlusive = pile, '
           'fricative = avant, nasale = après). La voyelle donne l\'aspect.</p>',
           '<p class="intro">Les 45 formes avec « manger » (<span class="lc">tiju-la kaki-pa-…</span> = je … le fruit). '
           'Le français ne distingue pas le neutre et le perfectif hors du passé simple : leur traduction est la même, '
           'la différence est expliquée dans la liste des aspects, sous la grille.</p><div class="grilleA">']
    for li, ligne in enumerate(A_CONS):
        for ti, c in enumerate(ligne):
            lignes = []
            for v, nom, sens in ASPECTS:
                A = c + v
                langue = "tiju-la kaki-pa" + ("" if A == "ta" else "-" + A)
                lignes.append(f'<tr><td class="lc">-{E(A)}</td><td><span class="pict">{ASPECT_PICT[v]}</span> {nom}</td>'
                              f'<td class="fr">{E(fr(langue))}</td></tr>')
            out.append(f'<article class="cadre"><header>{frise(ti, ANT_IDX[li])}<div><h3>-{c}…  ·  {TEMPS[ti]}, '
                       f'{ANT[li]}</h3><p>{E(CADRES[c])}</p></div></header>'
                       f'<table><tbody>{"".join(lignes)}</tbody></table></article>')
    out.append('</div><h3 class="sous">Les aspects</h3><ul class="aspects">' +
               "".join(f'<li><span class="pict">{ASPECT_PICT[v] or "·"}</span> <b>-{v}</b> {n} : {E(s)}</li>'
                       for v, n, s in ASPECTS) + "</ul></section>")
    return "".join(out)


def section_trame_b():
    lignes = []
    for e, en, es in EVID:
        cells = []
        for m, mn, ms in MODES:
            B = e + m
            langue = "wutin" + ("" if B == "wa" else "-" + B)
            cells.append(f'<td><div class="lc">-{E(B)}</div><div class="fr">{E(fr(langue))}</div></td>')
        lignes.append(f'<tr><th>{en}<small>{es}</small></th>{"".join(cells)}</tr>')
    tete = "".join(f"<th>{mn}<small>{ms}</small></th>" for _, mn, ms in MODES)
    return ('<section id="attitude"><h2>La source et le mode : trame B</h2><p class="intro">La consonne dit '
            'd\'où vient l\'information, la voyelle dit si l\'action est réelle, supposée, souhaitée, possible ou '
            'obligatoire. Exemple : <span class="lc">wutin</span> = il pleut.</p>'
            f'<div class="defile"><table class="tb"><thead><tr><th></th>{tete}</tr></thead><tbody>{"".join(lignes)}'
            '</tbody></table></div></section>')


def section_personnes():
    cartes = []
    for c, nom in PERSONNES:
        langue = "tiju-la kaki" + ("n" if c is None else "-" + c)
        cartes.append(f'<div class="ex"><div class="lc">{E(langue)}</div><div class="fr">{E(fr(langue))}</div>'
                      f'<div class="sens">{E(nom)}</div></div>')
    return ('<section id="personnes"><h2>Qui ? Trame C</h2><p class="intro">Juste après la racine. Le lieu de la '
            'consonne donne la personne (lèvres = 1re, avant = 2e, arrière = 3e), la voyelle le nombre. '
            'La 3e personne du singulier est un simple -n.</p>'
            f'<div class="exs">{"".join(cartes)}</div></section>')


def section_contrastes():
    out = ['<section id="contrastes"><h2>Ce qui change le sens</h2><p class="intro">Des séries où un seul trait '
           'change. La première ligne est la langue, la deuxième la traduction, la troisième le sens à retenir.</p>']
    for titre, expl, exs in CONTRASTES:
        out.append(f'<article class="paire"><h3>{E(titre)}</h3><p>{E(expl)}</p><div class="exs">'
                   + "".join(carte_exemple(l, s) for l, s in exs) + "</div></article>")
    return "".join(out) + "</section>"


def section_phrases():
    return ('<section id="phrases"><h2>Construire des phrases</h2><p class="intro">Les tournures de la '
            'spécification, chacune sur un exemple.</p><div class="exs">'
            + "".join(f'<div class="ex"><div class="tag">{E(t)}</div><div class="lc">{E(l)}</div>'
                      f'<div class="fr">{E(fr(l))}</div><div class="sens">{E(s)}</div></div>' for t, l, s in PHRASES)
            + "</div></section>")


STYLE = """
:root{color-scheme:light dark;--bg:#fff;--ink:#16181d;--mute:#5b6170;--band:#1f3c99;--line:#e3e6ee;--card:#f3f5fa;
--key:#e0561b;--lc:#1f3c99;--ref:#d6336c;--act:#1f9d55}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#101318;--ink:#e9ebf0;--mute:#9aa1b2;
--line:#262b36;--card:#171b23;--lc:#8fb0ff}}
:root[data-theme="dark"]{--bg:#101318;--ink:#e9ebf0;--mute:#9aa1b2;--line:#262b36;--card:#171b23;--lc:#8fb0ff}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Noto Sans",system-ui,sans-serif}
header.haut{background:var(--band);color:#fff;padding:28px max(5vw,16px)}
header.haut h1{margin:0 0 6px;font-size:clamp(28px,4vw,40px);line-height:1.05}
header.haut p{margin:0;opacity:.9;max-width:70ch}
nav.toc{position:sticky;top:0;z-index:2;background:var(--bg);border-bottom:1px solid var(--line);padding:8px max(4vw,16px);
display:flex;gap:6px;flex-wrap:wrap}
nav.toc a{color:var(--ink);text-decoration:none;font-weight:600;font-size:14px;padding:6px 10px;border-radius:8px}
nav.toc a:hover{background:var(--card)}
main{max-width:1100px;margin:0 auto;padding:12px max(4vw,16px) 60px}
h2{font-size:clamp(22px,3vw,28px);margin:36px 0 6px;scroll-margin-top:60px}
h3{font-size:17px;margin:0 0 4px}
.intro{color:var(--mute);max-width:78ch;margin:4px 0 14px}
.lc{font-family:ui-monospace,Consolas,"Cascadia Mono",monospace;font-weight:700;color:var(--lc);word-break:break-word}
.fr{font-weight:600}
.sens{color:var(--mute);font-size:14px}
.tag{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:var(--key)}
.grilleA{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:12px}
.cadre{border:1px solid var(--line);border-radius:14px;padding:12px;background:var(--card)}
.cadre header{display:flex;gap:10px;align-items:center;margin-bottom:6px}
.cadre header p{margin:0;color:var(--mute);font-size:13px}
.cadre table{width:100%;border-collapse:collapse;font-size:14px}
.cadre td{padding:4px 6px;border-top:1px solid var(--line);vertical-align:top}
.cadre td:first-child{width:46px}
.cadre td:nth-child(2){width:110px;color:var(--mute)}
svg.frise{width:150px;flex:none}
svg .axe{stroke:var(--line);stroke-width:3}
svg .maint{stroke:var(--mute);stroke-width:2}
svg .lb{font-size:8px;fill:var(--mute);text-anchor:middle}
svg .ref{fill:var(--ref)}
svg .act{fill:var(--act)}
svg .fl{stroke:var(--act);stroke-width:2;stroke-dasharray:3 2}
.pict{font-family:ui-monospace,Consolas,monospace;letter-spacing:-1px;color:var(--act)}
.sous{margin-top:18px}
.aspects{padding-left:18px;color:var(--mute)}
.defile{overflow-x:auto}
table.tb{border-collapse:collapse;min-width:720px;width:100%;font-size:14px}
table.tb th,table.tb td{border:1px solid var(--line);padding:8px;vertical-align:top;text-align:left}
table.tb th small{display:block;font-weight:400;color:var(--mute)}
.exs{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:10px}
.ex{border:1px solid var(--line);border-radius:12px;padding:10px 12px;background:var(--card);display:grid;gap:3px;align-content:start}
.paire{margin:18px 0;padding-top:4px}
.paire>p{color:var(--mute);margin:0 0 8px;max-width:78ch}
footer{color:var(--mute);font-size:13px;margin-top:40px}
"""


def main():
    page = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Exemples de la langue</title><style>{STYLE}</style></head><body>
<header class="haut"><h1>Exemples de la langue</h1><p>Toutes les formulations de la langue, chacune avec sa
traduction française, pour voir ce qui change le sens. Les traductions sont produites par la relecture du traducteur ;
les explications de la colonne « sens » sont écrites à la main.</p></header>
<nav class="toc"><a href="#contrastes">Ce qui change le sens</a><a href="#temps">Le temps (A)</a>
<a href="#attitude">Source et mode (B)</a><a href="#personnes">Personnes (C)</a><a href="#phrases">Phrases</a></nav>
<main>
{section_contrastes()}
{section_trame_a()}
{section_trame_b()}
{section_personnes()}
{section_phrases()}
<footer>Page générée par <code>outils/page_exemples.py</code> à partir du lexique et de la relecture.
Pour la régénérer : <code>py -3.13 outils/page_exemples.py</code>.</footer>
</main></body></html>"""
    chemin = os.path.join(RACINE, "web", "exemples.html")
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"ok : web/exemples.html ({len(page) // 1024} ko)")


if __name__ == "__main__":
    main()
