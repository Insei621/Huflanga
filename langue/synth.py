"""Synthèse de la langue : Piper (voix neuronale finnoise fi_FI-harri-medium), espeak-ng en secours.

Piper donne une voix naturelle ; il lui faut le paquet piper-tts et la voix dans
langue/data/externe/voix/ (voir wiki/Outils.md). Sans eux, on retombe sur espeak-ng (voix finnoise,
robotique). Forcer espeak : variable d'environnement HUFLANGA_VOIX=espeak.

Écriture d'entrée : celle du doc. Tirets ignorés (« tiju-la » = un mot).
Syllabe en MAJUSCULES = accentuée (« wiwa TIju-la »). Sans majuscule : aucun accent.
Les particules de négation (ʔ + voyelle) sont dites plus haut (ton haut).
"""
import os
import re
import subprocess
import tempfile
import unicodedata

import numpy as np
from scipy.io import wavfile

VOIX = "fi"
VITESSE = 80       # mots/minute espeak (110 était trop rapide)
HAUTEUR = 45       # hauteur normale (0-99)
HAUTEUR_NEG = 85   # hauteur de la négation (ton haut)

# graphie -> mnémonique espeak
CONS = {"ŋ": "N", "ʔ": "?", "p": "p", "t": "t", "k": "k", "f": "f", "s": "s",
        "x": "x", "m": "m", "n": "n", "w": "w", "l": "l", "j": "j", "b": "b", "d": "d",
        "g": "g", "v": "v", "h": "h", "r": "r",
        # noms propres écrits en API : approximation avec les sons de la voix finnoise
        "ʁ": "r", "ʒ": "s", "ʃ": "s", "ɲ": "nj", "ɡ": "g", "ə": "e", "ɛ": "e", "ɔ": "o", "ø": "Y", "œ": "Y",
        "y": "y", "ɥ": "y", "ɑ": "a", "ɪ": "i", "ʊ": "u", "ʈ": "t", "ʂ": "s", "z": "s", "b": "b",
        "̃": "N"}                                   # voyelle nasale (ɑ̃) -> voyelle + ŋ
for _c in "̀́̂̌":                    # tons des noms chinois : ignorés
    CONS[_c] = ""
VOY = set("aeiouɛɔøœəyɑɪʊ")


def phonemes(mot):
    """'TIjula' -> [('t',True),('i',True),('j',False),...] (phonème, accentué?)"""
    mot = unicodedata.normalize("NFD", mot)     # ǒ -> o + ton, ɑ̃ -> ɑ + nasale
    out, i = [], 0
    while i < len(mot):
        for c in ("tʃ", "Tʃ"):
            if mot[i:i + 2] == c:
                out.append(("tʃ", c[0].isupper()))
                i += 2
                break
        else:
            ch = mot[i]
            out.append((ch.lower(), ch.isupper()))
            i += 1
    return out


def syllabes(mot):
    """Découpe en syllabes CV ou CVn (n final de racine avant consonne ou en fin de mot)."""
    ph = phonemes(mot.replace("-", ""))
    syls, cur = [], []
    for idx, (p, up) in enumerate(ph):
        cur.append((p, up))
        if p in VOY:
            nxt = ph[idx + 1][0] if idx + 1 < len(ph) else None
            nxt2 = ph[idx + 2][0] if idx + 2 < len(ph) else None
            if nxt == "n" and (nxt2 is None or nxt2 not in VOY):
                continue  # le n sera rattaché comme coda
            syls.append(cur)
            cur = []
        elif p == "n" and syls is not None and cur and len(cur) >= 2 and cur[-2][0] in VOY:
            syls.append(cur)
            cur = []
    if cur:
        syls.append(cur)
    return syls


def vers_espeak(mot):
    out = []
    for syl in syllabes(mot):
        accent = any(up for _, up in syl)
        txt = "".join(CONS.get(p, p) for p, _ in syl)
        if not txt:
            continue
        out.append(("'" if accent else "%") + txt)
    return "".join(out)


# ------------------------------------------------------------------ Piper
DOSSIER_VOIX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "externe", "voix")
MODELE_PIPER = os.path.join(DOSSIER_VOIX, "fi_FI-harri-medium.onnx")
LENTEUR = 1.1          # length_scale de Piper : un peu plus lent que le finnois parlé
# graphie -> phonème IPA connu de la voix finnoise (w, x, ʔ n'existent pas en finnois : sons voisins)
IPA = {"p": "p", "t": "t", "k": "k", "f": "f", "s": "s", "x": "h", "m": "m", "n": "n", "ŋ": "ŋ",
       "w": "v", "l": "l", "j": "j", "ʔ": "", "tʃ": "tʃ", "a": "a", "e": "e", "i": "i", "o": "o", "u": "u",
       "b": "b", "d": "d", "g": "ɡ", "ɡ": "ɡ", "v": "v", "h": "h", "r": "r",
       # noms propres écrits en API
       "ʁ": "r", "ʒ": "ʃ", "ʃ": "ʃ", "ɲ": "nj", "ə": "e", "ɛ": "e", "ɔ": "o", "ø": "ø", "œ": "ø",
       "y": "y", "ɥ": "y", "ɑ": "a", "ɪ": "i", "ʊ": "u", "ʈ": "t", "ʂ": "ʃ", "z": "s", "̃": "ŋ"}
for _c in "̀́̂̌":
    IPA[_c] = ""
_VOIX_PIPER = None


def vers_ipa(mot):
    """'TIju-la' -> 'tˈijula' : l'accent (majuscules) se marque devant la voyelle, comme dans les
    données d'entraînement de la voix ; un mot sans majuscule reste sans accent (comme « ja », « se »)."""
    out = []
    neg = mot.startswith("ʔ")       # négation : accentuée, c'est ce qui la fait monter
    for syl in syllabes(mot):
        accent = neg or any(up for _, up in syl)
        for p, _ in syl:
            if p in VOY and accent:
                out.append("ˈ")
                accent = False
            out.append(IPA.get(p, p if p.isalpha() else ""))
    return "".join(out)


def _piper():
    global _VOIX_PIPER
    if _VOIX_PIPER is None:
        from piper import PiperVoice
        _VOIX_PIPER = PiperVoice.load(MODELE_PIPER)
    return _VOIX_PIPER


def piper_disponible():
    if os.environ.get("HUFLANGA_VOIX", "").lower() == "espeak" or not os.path.exists(MODELE_PIPER):
        return False
    try:
        import piper  # noqa: F401
        return True
    except ImportError:
        return False


def _piper_dire(mots, fin):
    """Mots de la langue -> (sr, signal) ; fin = ponctuation qui règle l'intonation (. , ? !)."""
    from piper import SynthesisConfig
    v = _piper()
    phon = list(" ".join(vers_ipa(m) for m in mots)) + [fin]
    ids = v.phonemes_to_ids(phon)
    x = v.phoneme_ids_to_audio(ids, SynthesisConfig(length_scale=LENTEUR))
    x = np.asarray(x, dtype=np.float32).reshape(-1)
    return v.config.sample_rate, x


def _egaliser(x, cible=0.12):
    """Même volume pour chaque morceau : Piper rend les énoncés courts beaucoup plus bas."""
    pic = float(np.max(np.abs(x))) if len(x) else 0.0
    if pic <= 0:
        return x
    actif = x[np.abs(x) > 0.1 * pic]
    rms = float(np.sqrt(np.mean(actif ** 2)))
    return x * min(cible / rms, 0.95 / pic)


def _trouver_espeak():
    import shutil
    for c in ("espeak-ng", r"C:\Program Files\eSpeak NG\espeak-ng.exe", r"C:\Program Files (x86)\eSpeak NG\espeak-ng.exe"):
        if shutil.which(c) or os.path.exists(c):
            return c
    raise RuntimeError("espeak-ng introuvable : installe-le (voir README.md)")


def _espeak(phon, hauteur, chemin):
    subprocess.run([_trouver_espeak(), "-v", VOIX, "-s", str(VITESSE), "-p", str(hauteur),
                    "-w", chemin, f"[[{phon}]]"], check=True)
    sr, x = wavfile.read(chemin)
    return sr, x.astype(np.float32) / 32768.0


def _rogner(x, seuil=0.01):
    idx = np.where(np.abs(x) > seuil)[0]
    if len(idx) == 0:
        return x
    return x[max(idx[0] - 200, 0): idx[-1] + 200]


def clic(sr, sorte="ǀ", rng=None):
    """Clics synthétiques.
    ǀ dental : transitoire bref et aigu (« tss »)
    ǁ latéral : bruit plus long et plus grave, frotté (clic du cavalier)
    ǃ alvéolaire : « pop » sourd et résonant (bouchon)
    ʘ bilabial : « bisou », pop grave des lèvres"""
    rng = rng or np.random.default_rng(0)
    if sorte == "ǁ":
        n = int(0.035 * sr); t = np.arange(n) / sr
        env = np.exp(-t / 0.009) * (1 - np.exp(-t / 0.002))
        bruit = rng.normal(0, 1, n)
        k = np.exp(-np.arange(12) / 3.0); bruit = np.convolve(bruit, k / k.sum(), "same")
        son = env * (bruit + 0.5 * np.sin(2 * np.pi * 2200 * t))
    elif sorte == "ʘ":
        n = int(0.025 * sr); t = np.arange(n) / sr
        env = np.exp(-t / 0.004) * (1 - np.exp(-t / 0.0006))
        son = env * (np.sin(2 * np.pi * 650 * t) + 0.35 * np.sin(2 * np.pi * 1300 * t))
    elif sorte == "ǃ":
        n = int(0.02 * sr); t = np.arange(n) / sr
        env = np.exp(-t / 0.003)
        son = env * (np.sin(2 * np.pi * 1400 * t) + 0.4 * np.sin(2 * np.pi * 2600 * t))
    else:
        n = int(0.012 * sr); t = np.arange(n) / sr
        env = np.exp(-t / 0.0018)
        son = env * (np.sin(2 * np.pi * 3500 * t) + 0.6 * np.sin(2 * np.pi * 5200 * t))
        son += 0.25 * env * rng.normal(0, 1, n)
    son /= np.max(np.abs(son))
    silence = np.zeros(int(0.035 * sr), np.float32)  # occlusion avant le relâchement
    return np.concatenate([silence, 0.9 * son, np.zeros(int(0.01 * sr))]).astype(np.float32)


def _blocs(phrase, neg_a_part=True):
    mots = [m for m in re.split(r"[\s,.;:!?]+", phrase.strip()) if m]
    blocs, cur = [], []
    for m in mots:
        if m[0] in "ǀǁǃʘ":
            if cur:
                blocs.append(("n", cur))
                cur = []
            blocs.append(("clic" + m[0], [m[1:]] if len(m) > 1 else []))
        elif m.startswith("ʔ") and neg_a_part:
            if cur:
                blocs.append(("n", cur))
                cur = []
            blocs.append(("neg", [m]))
        else:
            cur.append(m)
    if cur:
        blocs.append(("n", cur))
    return mots, blocs


def dire(phrase, moteur=None):
    """Renvoie (sr, signal float) pour une phrase. La négation est rendue à part, plus haut.
    moteur : "piper", "espeak" ou None (Piper s'il est installé)."""
    if moteur is None:
        moteur = "piper" if piper_disponible() else "espeak"
    if moteur == "piper":
        return _dire_piper(phrase)
    return _dire_espeak(phrase)


def _dire_piper(phrase):
    # la négation reste dans le fil de la phrase : dite seule, une voyelle sonne mal avec Piper
    mots, blocs = _blocs(phrase, neg_a_part=False)
    # intonation de fin : question (ha …, ou « ? »), exclamation / ordre (hi, he, « ! »), sinon affirmation
    t = phrase.strip()
    tete = mots[0].lower() if mots else ""
    fin = "?" if t.endswith("?") or tete == "ha" else "!" if t.endswith("!") or tete in ("he", "hi") else "."
    morceaux, sr = [], 22050
    for i, (kind, ms) in enumerate(blocs):
        dernier = i == len(blocs) - 1
        if kind.startswith("clic") and not ms:
            morceaux.append(clic(sr, kind[-1]))
            continue
        sr, x = _piper_dire(ms, fin if dernier else ",")
        x = _egaliser(_rogner(x, 0.1 * float(np.max(np.abs(x)))))
        if kind.startswith("clic"):
            x = np.concatenate([clic(sr, kind[-1]), x])
        morceaux.append(x)
    pause = np.zeros(int(0.04 * sr), dtype=np.float32)
    out = []
    for m in morceaux:
        out += [m, pause]
    x = np.concatenate(out) if out else np.zeros(1, np.float32)
    return sr, x * (0.9 / max(float(np.max(np.abs(x))), 1e-6))


def _dire_espeak(phrase):
    mots, blocs = _blocs(phrase)
    morceaux, sr = [], 22050
    with tempfile.TemporaryDirectory() as d:
        for i, (kind, ms) in enumerate(blocs):
            if kind.startswith("clic") and not ms:
                morceaux.append(clic(22050, kind[-1]))
                continue
            phon = " ".join(vers_espeak(m) for m in ms)
            sr, x = _espeak(phon, HAUTEUR_NEG if kind == "neg" else HAUTEUR, os.path.join(d, f"{i}.wav"))
            x = _rogner(x) if (len(blocs) > 1 or kind.startswith("clic")) else x
            if kind.startswith("clic"):
                x = np.concatenate([clic(sr, kind[-1]), x])
            morceaux.append(x)
    if len(morceaux) == 1:
        return sr, morceaux[0]
    pause = np.zeros(int(0.03 * sr), dtype=np.float32)
    out = []
    for m in morceaux:
        out += [m, pause]
    return sr, np.concatenate(out)


def bruiter(x, snr_db, rng):
    """Ajoute un bruit blanc au rapport signal/bruit voulu (calculé sur la parole)."""
    actif = x[np.abs(x) > 0.02]
    p_sig = np.mean(actif ** 2) if len(actif) else np.mean(x ** 2)
    p_bruit = p_sig / (10 ** (snr_db / 10))
    pad = np.zeros(int(0.25 * 22050), dtype=np.float32)
    x = np.concatenate([pad, x, pad])
    y = x + rng.normal(0, np.sqrt(p_bruit), len(x)).astype(np.float32)
    return y / max(1.0, np.max(np.abs(y)) * 1.05)


def en_mp3(sr, x, chemin):
    with tempfile.NamedTemporaryFile(suffix=".wav") as t:
        wavfile.write(t.name, sr, (np.clip(x, -1, 1) * 32767).astype(np.int16))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", t.name, "-b:a", "64k", chemin],
                       check=True)


if __name__ == "__main__":
    for m in ["kakin-pi", "wiwa", "TIju-la", "tʃa", "ʔa", "pelu-wa"]:
        print(m, "->", vers_espeak(m))


def en_wav_lire(sr, x, chemin=None):
    """Écrit le son dans un WAV et le joue avec le lecteur du système."""
    import platform
    import shutil
    chemin = chemin or os.path.join(os.getcwd(), "derniere_phrase.wav")
    wavfile.write(chemin, sr, (np.clip(x, -1, 1) * 32767).astype(np.int16))
    syst = platform.system()
    if syst == "Windows":
        import winsound
        winsound.PlaySound(chemin, winsound.SND_FILENAME)
    elif syst == "Darwin":
        subprocess.run(["afplay", chemin])
    else:
        for lecteur in (["paplay"], ["aplay", "-q"], ["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet"]):
            if shutil.which(lecteur[0]):
                subprocess.run(lecteur + [chemin])
                break
    return chemin
