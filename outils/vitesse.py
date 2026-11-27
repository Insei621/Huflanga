"""Mesure de vitesse des lectures en phrases : modèle × requêtes en parallèle.

  py -3.13 outils/vitesse.py [--n 48] [--modeles qwen2.5:7b qwen2.5:3b] [--parallele 1 4]

Mêmes options pour chaque essai (paires de racines tirées au hasard, graine fixe). Le premier appel de chaque
modèle sert à le charger et n'est pas compté.
"""
import argparse
import os
import random
import sys
import time

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, "outils"))
import composeur as C  # noqa: E402
from langue.lexique import RACINES  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=48)
    ap.add_argument("--modeles", nargs="+", default=["qwen2.5:7b", "qwen2.5:3b"])
    ap.add_argument("--parallele", nargs="+", type=int, default=[1, 4])
    a = ap.parse_args()
    C.VERBEUX = True
    noms = sorted({i["fr"] for i in RACINES.values() if i["classe"] == "nom" and " " not in i["fr"]})
    rng = random.Random(1)
    opts = [f"{rng.choice(noms)}+{rng.choice(noms)}" for _ in range(a.n)]
    print(f"{a.n} options, lots de 12\n")
    for m in a.modeles:
        print(f"chargement de {m} …", flush=True)
        C.VERBEUX = False
        C.lectures(opts[:2], m, parallele=1)                   # chargement
        C.VERBEUX = True
        for p in a.parallele:
            print(f"  {m}, {p} requête(s) à la fois :", flush=True)
            t = time.time()
            res = C.lectures(opts, m, parallele=p)
            dt = time.time() - t
            print(f"  {m:12} parallèle {p} : {dt:6.1f} s  ({dt / a.n:.2f} s par option, {len(res)}/{a.n} lues)",
                  flush=True)
        print(f"  toutes les lectures de {m} :", flush=True)
        for o, l in res.items():
            print(f"      {o:22} → {' | '.join(l)}")
        C.decharger(m)


if __name__ == "__main__":
    main()
