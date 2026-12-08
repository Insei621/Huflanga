"""Version en ligne de Construire (GitHub Pages) : une page sans serveur.

  python outils/page_construire.py      écrit le site dans _site/

La page est celle de langue/interface.py (une seule source). Les appels au serveur local
(/api/...) sont remplacés par le même code Python, exécuté dans le navigateur avec Pyodide.
Ni spaCy ni la voix n'y sont : l'onglet Traduire et le bouton Écouter sont masqués.
"""
import ast
import os
import shutil

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(RACINE, "_site")
PYODIDE = "https://cdn.jsdelivr.net/pyodide/v0.27.2/full/"
FICHIERS = ["langue/__init__.py", "langue/lexique.py", "langue/conjugaison.py", "langue/inverse.py",
            "langue/decomposer.py", "langue/data/lexique.csv", "langue/data/composes.csv"]

# même réponses que le serveur de langue/interface.py
PONT_PY = """
import json
from langue import inverse
from langue.decomposer import decomposer
from langue.lexique import RACINES, COMPOSES, LEX

def api(chemin, corps):
    try:
        if chemin == "/api/lexique":
            rep = [{"fr": i["fr"], "r": [r], "c": i["classe"], "g": i.get("genre") or ""} for r, i in RACINES.items()]
            rep += [{"fr": m, "r": [r], "c": RACINES[r]["classe"], "g": RACINES[r].get("genre") or ""}
                    for m, r in LEX.items() if m != RACINES[r]["fr"]]
            rep += [{"fr": m, "r": c["parties"], "c": c["classe"], "g": c.get("genre") or ""} for m, c in COMPOSES.items()]
        else:
            phrase = json.loads(corps or "{}").get("phrase", "")
            if chemin == "/api/decomposer":
                etat, notes = decomposer(phrase)
                rep = {"etat": etat, "notes": notes}
            elif chemin == "/api/traduire":     # seul le sens langue -> français existe ici
                traduction, notes, glose = inverse.traduire(phrase)
                rep = {"traduction": traduction, "notes": notes, "glose": glose}
            else:
                rep = {"erreur": "indisponible en ligne"}
    except Exception as e:
        rep = {"erreur": f"{type(e).__name__} : {e}"}
    return json.dumps(rep, ensure_ascii=False)
"""

PONT_JS = """<script src="__PYODIDE__pyodide.js"></script>
<script>
{
const vraiFetch=window.fetch.bind(window);
const pret=(async()=>{
  const py=await loadPyodide({indexURL:'__PYODIDE__'});
  py.FS.mkdirTree('/home/pyodide/langue/data');
  for(const f of __FICHIERS__.concat('pont.py')){
    const r=await vraiFetch(f,{cache:'no-cache'}); if(!r.ok) throw new Error(f+' introuvable');
    py.FS.writeFile(f,await r.text());
  }
  py.runPython('import sys; sys.path.insert(0, ".")');
  return py.pyimport('pont').api;
})();
window.fetch=async(url,opts)=>{
  if(!String(url).startsWith('/api/')) return vraiFetch(url,opts);
  const api=await pret;
  return new Response(api(String(url),opts?.body||''),{headers:{'Content-Type':'application/json'}});
};
}
</script>
"""

REMPLACEMENTS = [
    ("<title>Traducteur</title>", "<title>Construire - Huflanga</title>"),
    ("</style></head>", "#o-trad,#o-cons,#c-play,#c-vers{display:none}\n</style></head>"),
    ("<h1>Traducteur</h1>", "<h1>Construire</h1>"),
    ('<section id="tab-cons" hidden>', '<section id="tab-cons">'),
    ('<section id="tab-trad">', '<section id="tab-trad" hidden>'),
    ('href="/exemples"', 'href="exemples.html"'),
    ('<div class="cases" id="cases"></div>',
     '<div class="cases" id="cases"><p class="hint">Chargement du lexique (quelques secondes la première fois)…</p></div>'),
]
SOUS_TITRE = ("Fabrique une phrase de Huflanga case par case et lis son sens en français. "
              "Tout tourne dans ton navigateur ; la traduction depuis le français et la voix "
              "demandent la version installée.")


def page_interface():
    """La constante PAGE de langue/interface.py, lue sans importer le module (numpy, spaCy)."""
    with open(os.path.join(RACINE, "langue", "interface.py"), encoding="utf-8") as f:
        arbre = ast.parse(f.read())
    for noeud in arbre.body:
        if isinstance(noeud, ast.Assign) and getattr(noeud.targets[0], "id", "") == "PAGE":
            return noeud.value.value
    raise SystemExit("PAGE introuvable dans langue/interface.py")


def remplacer(page, avant, apres):
    if page.count(avant) != 1:
        raise SystemExit(f"interface.py a changé : « {avant} » attendu une fois")
    return page.replace(avant, apres)


def main():
    page = page_interface()
    for avant, apres in REMPLACEMENTS:
        page = remplacer(page, avant, apres)
    debut = page.index("<header>")
    p, fin = page.index("<p>", debut), page.index("</p>", debut)
    page = page[:p + 3] + SOUS_TITRE + page[fin:]
    pont = PONT_JS.replace("__PYODIDE__", PYODIDE).replace("__FICHIERS__", str(FICHIERS))
    page = remplacer(page, "</main>\n<script>", "</main>\n" + pont + "<script>")

    shutil.rmtree(SITE, ignore_errors=True)
    os.makedirs(os.path.join(SITE, "langue", "data"))
    for f in FICHIERS:
        shutil.copy(os.path.join(RACINE, f), os.path.join(SITE, f))
    shutil.copy(os.path.join(RACINE, "web", "exemples.html"), SITE)
    for nom, contenu in (("index.html", page), ("pont.py", PONT_PY), (".nojekyll", "")):
        with open(os.path.join(SITE, nom), "w", encoding="utf-8") as f:
            f.write(contenu)
    print(f"ok : {SITE}")


if __name__ == "__main__":
    main()
