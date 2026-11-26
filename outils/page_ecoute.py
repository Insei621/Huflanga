"""Génère web/ecoute.html : page d'écoute et de tests (HTML autonome, audio intégré).

Usage (depuis la racine du dépôt) : python outils/page_ecoute.py
Nécessite espeak-ng et ffmpeg.
"""
import base64
import html
import json
import os
import random
import tempfile

import numpy as np

import sys
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from langue.synth import bruiter, dire, en_mp3  # noqa: E402

GRAINE = 7
rng_np = np.random.default_rng(GRAINE)
rng = random.Random(GRAINE)
CHIFFRES = ["da", "ve", "di", "vo", "du", "va", "de", "vi", "do", "vu"]
TMP = tempfile.mkdtemp()
_n = [0]


def audio(phrase, snr=None):
    sr, x = dire(phrase)
    if snr is not None:
        x = bruiter(x, snr, rng_np)
    else:
        x = np.concatenate([np.zeros(2000, np.float32), x, np.zeros(2000, np.float32)])
    _n[0] += 1
    p = os.path.join(TMP, f"{_n[0]}.mp3")
    en_mp3(sr, x, p)
    return "data:audio/mpeg;base64," + base64.b64encode(open(p, "rb").read()).decode()


# ---------- Écoute ----------
ECOUTE = [
    ("Chiffres 0 à 9", [(c, str(i)) for i, c in enumerate(CHIFFRES)]),
    ("Puissances", [("ga", "10"), ("ge", "100"), ("gi", "mille"), ("go", "million"), ("gu", "milliard")]),
    ("Exposant, virgule, moins", [("ba", "× 10 puissance +"), ("bu", "× 10 puissance −"), ("bi", "virgule"), ("be", "moins")]),
    ("Négation (coup de glotte + ton haut)", [("ʔa", "pas"), ("ʔe", "pas encore"), ("ʔi", "pas du tout"),
                                              ("ʔo", "ne… plus"), ("ʔu", "jamais")]),
    ("Particule de phase : le signe ǀ (une barre droite) note le clic « tss »", [("ǀa", "« tss-a » : se mettre à"), ("ǀe", "« tss-e » : continuer"), ("ǀi", "« tss-i » : finir de"),
                            ("ǀo", "« tss-o » : arrêter de"), ("ǀu", "« tss-u » : recommencer")]),
    ("Valence : le signe ǁ (deux barres) note le clic du cavalier", [("ǁa", "« clic-a » : faire faire"), ("ǁe", "« clic-e » : l'un l'autre")]),
    ("Ouverture de proposition : le signe ʘ note le clic « bisou »", [("ʘ", "ouvre une proposition enchâssée")]),
    ("Particules de phrase", [("ha", "question"), ("he", "ordre"), ("hi", "exclamation"), ("ho", "topique")]),
    ("Pronoms", [("ripa", "moi"), ("ruta", "toi"), ("rusa", "vous (politesse)"), ("raka", "lui"),
                 ("rexa", "elle"), ("roŋa", "ça"), ("ripi", "nous (sans toi)"), ("ripo", "nous (avec toi)"),
                 ("ruti", "vous"), ("raki", "eux"), ("rexi", "elles"), ("raku", "on")]),
    ("Phrases", [
        ("pelu-wa tiju-la kakin", "Pierre mange le fruit."),
        ("ha pelu-wa tiju-la kakin", "Pierre mange-t-il le fruit ?"),
        ("pelu-wa mami-pa tiju-la kakin", "Pierre mange le fruit dans la maison."),
        ("pelu-wa ve tiju-la kakin-pi", "Pierre mangea un fruit."),
        ("kakin-pi ǀa", "Il se mit à manger."),
        ("ripa-wa kaki-pa", "Moi, je mange."),
        ("ho tiju-la, pelu-wa kakin", "Le fruit, Pierre le mange."),
        ("wiwa TIju-la", "Le fruit rouge."),
        ("tupu WIwa TIju-la", "Le grand fruit rouge."),
        ("du-ge di-ga vi", "427 (mots de puissance)"),
        ("vo ba de", "3 000 000 (chiffres + exposant)"),
        ("vo bi ve du", "3,14"),
        ("be va", "−5"),
        ("ha potu-wa tupu ve TIju-la kakin-sa", "Qui a mangé le plus grand fruit ?"),
        ("ʘ mupu KAkin malu, ripa-ka wili-wa ripa-na tupun", "Mon frère est plus grand que moi parce qu'il mange beaucoup."),
        ("rexa-wa ripa-sa ʘ nowa-ta wutin-ma pali-la talun-pi", "Elle m'a dit qu'il pleuvrait demain."),
        ("he ruta-ka piso-la jato-ta tapi kita-le juka-ta", "Range ta chambre et lave-toi les mains !"),
        ("ripa-ka ʘ ǃ mimi JImi-la lanun VE towu-wa tukin", "J'ai un chat qui s'appelle Mimi."),
        ("ho teke-la, ripa-ka liki-wa suwun-pi, tapi mina-wa ripa-la jaken-pi ǁa", "Le livre a été écrit par mon père, et ça m'a fait pleurer."),
    ]),
]

# ---------- Tests ----------
tests = []

# T1 chiffres
items = []
for snr in [6] * 4 + [0] * 4 + [-6] * 4:
    n = [rng.randrange(1, 10)] + [rng.randrange(10) for _ in range(2)]
    items.append({"src": audio(" ".join(CHIFFRES[d] for d in n), snr), "rep": "".join(map(str, n)),
                  "info": ("0 dB" if snr == 0 else f"{snr:+d} dB")})
tests.append({"id": "t1", "titre": "Test 1 : chiffres dans le bruit",
              "consigne": "Tape les 3 chiffres entendus (ex. 427). Le bruit augmente tous les 4 items.",
              "type": "texte", "items": items})

# T clics
items = []
for snr in [None] * 6 + [6] * 6:
    c = rng.choice(["ǀ", "ǁ", "ʘ"])
    v = rng.choice("aeiou")
    ph = f"kakin-pi {c}{v}" if c != "ʘ" else "kakin-pi ʘ teke-la"
    items.append({"src": audio(ph, snr), "rep": c,
                  "info": "sans bruit" if snr is None else ("0 dB" if snr == 0 else f"{snr:+d} dB")})
tests.append({"id": "t2", "titre": "Test 2 : ǀ, ǁ ou ʘ ?",
              "consigne": "Après « kakin-pi », quel clic entends-tu : ǀ (« tss », phase), ǁ (cavalier, valence) ou ʘ (bisou, proposition) ?",
              "type": "choix", "choix": ["ǀ", "ǁ", "ʘ"], "items": items})

# T3 accent
items = []
for snr in [None] * 6 + [6] * 6:
    acc = rng.random() < 0.5
    ph = "wiwa TIju-la kakin" if acc else "wiwa tiju-la kakin"
    items.append({"src": audio(ph, snr), "rep": "oui" if acc else "non",
                  "info": "sans bruit" if snr is None else ("0 dB" if snr == 0 else f"{snr:+d} dB")})
tests.append({"id": "t3", "titre": "Test 3 : accent après l'épithète",
              "consigne": "« wiwa tiju-la kakin » : entends-tu un accent sur « ti » ?",
              "type": "choix", "choix": ["oui", "non"], "items": items})

# ---------- HTML ----------
def esc(s):
    return html.escape(s)


ecoute_html = []
for titre, lst in ECOUTE:
    rows = "".join(
        f'<div class="ex"><button class="play" data-src="{audio(t)}">▶</button>'
        f'<span class="lang">{esc(t)}</span><span class="fr">{esc(fr)}</span></div>' for t, fr in lst)
    ecoute_html.append(f"<h3>{esc(titre)}</h3><div class='grid'>{rows}</div>")

page = open(os.path.join(RACINE, "web", "src", "ecoute_modele.html"), encoding="utf-8").read()
page = page.replace("/*ECOUTE*/", "".join(ecoute_html))
page = page.replace("/*TESTS*/", json.dumps(tests, ensure_ascii=False))
sortie = os.path.join(RACINE, "web", "ecoute.html")
open(sortie, "w", encoding="utf-8").write(page)
print("ok :", sortie, os.path.getsize(sortie) // 1024, "Ko")
