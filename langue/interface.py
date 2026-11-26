"""Interface locale du traducteur, dans le navigateur.

  python -m langue.interface            ouvre http://localhost:8765
  python -m langue.interface --port 9000 --pas-de-navigateur

Tout reste sur ton ordinateur : un petit serveur local (bibliothèque standard de Python)
sert la page, le traducteur tourne en arrière-plan et la voix vient d'espeak-ng.
"""
import io
import json
import os
import sys
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

import numpy as np
from scipy.io import wavfile

from langue.traducteur import Traducteur
from langue import inverse

VERROU = threading.Lock()
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PAGE = r"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Traducteur</title>
<style>
:root{color-scheme:light dark;--bg:light-dark(#fff,#101318);--ink:light-dark(#16181d,#e9ebf0);--mute:light-dark(#5b6170,#9aa1b2);
--band:#1f3c99;--line:light-dark(#e3e6ee,#262b36);--card:light-dark(#f3f5fa,#171b23);--key:#ff5a36;--warn:light-dark(#b0123b,#ff7f9e)}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Noto Sans",system-ui,sans-serif}
header{background:var(--band);color:#fff;padding:28px max(5vw,16px)}
h1{margin:0 0 6px;font-size:clamp(28px,4vw,40px);line-height:1.05}
header p{margin:0;opacity:.9;max-width:64ch}
main{max-width:980px;margin:0 auto;padding:24px max(4vw,16px) 48px}
textarea{width:100%;min-height:110px;font:inherit;font-size:18px;padding:12px;border:1px solid var(--line);border-radius:12px;background:var(--bg);color:var(--ink);resize:vertical}
.bar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-top:10px}
button,.btn{font:inherit;font-weight:600;min-height:44px;padding:0 18px;border:0;border-radius:10px;background:var(--band);color:#fff;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center}
.ghost{background:transparent;border:1px solid var(--line);color:var(--ink)}
.play{background:var(--key)}
button:disabled{opacity:.5;cursor:default}
button:focus-visible,textarea:focus-visible,.btn:focus-visible{outline:3px solid var(--key);outline-offset:2px}
.hint{color:var(--mute);font-size:14px}
.out{margin-top:20px;background:var(--card);border-radius:14px;padding:18px}
.res{font-size:clamp(22px,3.2vw,30px);font-weight:800;word-break:break-word}
.src{color:var(--mute);margin-top:4px}
ul.notes{margin:10px 0 0;padding-left:18px;color:var(--warn);font-size:15px}
h2{font-size:18px;margin:28px 0 8px}
.hist{display:grid;gap:8px}
.hist div{border-bottom:1px solid var(--line);padding:8px 0;cursor:pointer}
.hist b{display:block}
.hist span{color:var(--mute);font-size:14px}
.err{color:var(--warn)}
/* analyse surlignée : une couleur par fonction, la même dans les deux langues */
:root{--f-sujet:#2f6fe0;--f-objet:#e0561b;--f-verbe:#1f9d55;--f-lieu:#8a4dea;--f-temps:#d6336c;
--f-negation:#c92a2a;--f-possesseur:#0b8fa3;--f-avec:#d4900a;--f-destinataire:#6741d9;--f-subordonnee:#6c757d;
--f-adverbe:#a8571c;--f-phrase:#495057;--f-nombre:#5c7cfa;--f-autre:#868e96}
.ana{margin-top:16px;border-top:1px solid var(--line);padding-top:14px}
.ana h3{margin:0 0 8px;font-size:16px}
.ligne{font-size:clamp(17px,2.4vw,21px);line-height:2.1;word-break:break-word;margin:2px 0}
.ligne .lab{display:inline-block;min-width:76px;color:var(--mute);font-size:13px;font-weight:600;text-transform:uppercase;letter-spacing:.04em}
mark.seg{background:color-mix(in srgb,var(--c) 20%,transparent);color:inherit;border-bottom:3px solid var(--c);
border-radius:4px;padding:1px 2px;cursor:help;transition:background .12s}
mark.seg.on,.rang.on{background:color-mix(in srgb,var(--c) 42%,transparent)}
.rangs{display:grid;gap:6px;margin-top:12px}
.rang{display:grid;grid-template-columns:118px minmax(0,1fr) minmax(0,1fr);gap:4px 12px;align-items:start;
padding:8px 10px;border-radius:10px;border-left:4px solid var(--c);background:color-mix(in srgb,var(--c) 7%,transparent)}
.rang .chip{font-weight:700;color:var(--c);font-size:14px}
.rang .fr{font-weight:600}.rang .lc{font-weight:700;font-family:ui-monospace,Consolas,monospace}
.rang .ex{grid-column:1/-1;color:var(--mute);font-size:14px}
@media (max-width:640px){.rang{grid-template-columns:minmax(0,1fr)}.rang .ex{grid-column:auto}}
@media (prefers-color-scheme:dark){mark.seg{background:color-mix(in srgb,var(--c) 30%,transparent)}}
</style></head><body>
<header><h1>Traducteur</h1><p>Français ↔ langue construite. Le sens est détecté tout seul. Analyse du français par spaCy, traduction par les règles de la spécification, voix par espeak-ng. Tout tourne sur ton ordinateur.</p></header>
<main>
<label for="in" class="hint">Phrase en français ou dans la langue (Ctrl + Entrée pour traduire)</label>
<textarea id="in">Mon frère mangera une pomme.</textarea>
<div class="bar"><button id="go">Traduire</button><select id="sens" aria-label="Sens de traduction" class="ghost btn"><option value="auto">Sens : automatique</option><option value="fr">Français → langue</option><option value="inverse">Langue → français</option></select><span class="hint" id="etat"></span></div>
<div class="out" id="out" hidden>
  <div class="res" id="res"></div><div class="src" id="src"></div><div class="src" id="glose"></div>
  <ul class="notes" id="notes"></ul>
  <div class="ana" id="ana" hidden>
    <h3>Comment la phrase est traduite</h3>
    <div class="hint">Chaque couleur est une fonction de la phrase. Survole une partie pour voir son équivalent.</div>
    <div class="ligne" id="ana-fr"></div><div class="ligne" id="ana-lc"></div>
    <div class="rangs" id="ana-rangs"></div>
  </div>
  <div class="bar"><button class="play" id="play">▶ Écouter</button><a class="btn ghost" id="dec" target="_blank">Décoder dans l'atelier</a><button class="ghost" id="copy">Copier</button></div>
  <audio id="audio"></audio>
</div>
<h2>Historique</h2><div class="hist" id="hist"><span class="hint">Les traductions de la session s'affichent ici.</span></div>
</main>
<script>
{
const $=id=>document.getElementById(id); const hist=[]; let cur=null;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function show(r){
  cur=r; $('out').hidden=false; $('res').textContent=r.traduction; $('src').textContent=r.phrase;
  $('glose').textContent=r.glose?('Mot à mot : '+r.glose):'';
  $('notes').innerHTML=r.notes.map(n=>`<li>${esc(n)}</li>`).join('');
  $('dec').href='/atelier?d='+encodeURIComponent(r.langue);
  analyse(r);
}
const NOMS={sujet:'Sujet',objet:'Objet',verbe:'Verbe',lieu:'Lieu',temps:'Temps',négation:'Négation',
  possesseur:'Possesseur',avec:'Avec',destinataire:'Destinataire',subordonnée:'Subordonnée',adverbe:'Adverbe',
  phrase:'Type de phrase',nombre:'Nombre',autre:'Mot-outil'};
const coul=f=>'var(--f-'+f.normalize('NFD').replace(/[\u0300-\u036f]/g,'')+', var(--f-autre))';
const norm=w=>w.toLowerCase().replace(/’/g,"'").replace(/^-+/,'').replace(/[.,;:]+$/,'');
// surligne dans texte les mots de chaque segment (premier mot libre identique)
function surligner(texte,segs,cle,re){
  const toks=[]; let m; re.lastIndex=0;
  while((m=re.exec(texte))) toks.push({s:m.index,e:m.index+m[0].length,w:norm(m[0]),seg:-1});
  segs.forEach((sg,i)=>{ for(const bloc of sg[cle]) for(const w of String(bloc).split(/\s+/)){
    const n=norm(w); if(!n) continue; const t=toks.find(t=>t.seg<0&&t.w===n); if(t) t.seg=i; }});
  let html='',pos=0;
  for(const t of toks){
    html+=esc(texte.slice(pos,t.s)); const mot=esc(texte.slice(t.s,t.e));
    html+=t.seg<0?mot:`<mark class="seg" data-s="${t.seg}" style="--c:${coul(segs[t.seg].fonction)}" title="${esc(NOMS[segs[t.seg].fonction]||segs[t.seg].fonction)}">${mot}</mark>`;
    pos=t.e;
  }
  return html+esc(texte.slice(pos));
}
function analyse(r){
  const segs=r.analyse||[]; $('ana').hidden=!segs.length; if(!segs.length) return;
  const reFr=/[\p{L}\p{N}\p{M}]+['’]?|[?!]/gu, reLc=/[^\s,.;:]+/gu;
  const versLangue=r.langue===r.traduction;
  const fr=versLangue?r.phrase:r.traduction, lc=r.langue;
  $('ana-fr').innerHTML='<span class="lab">Français</span>'+(versLangue?surligner(fr,segs,'fr',reFr):esc(fr));
  $('ana-lc').innerHTML='<span class="lab">Langue</span>'+surligner(lc,segs,'lc',reLc);
  $('ana-rangs').innerHTML=segs.map((s,i)=>`<div class="rang" data-s="${i}" style="--c:${coul(s.fonction)}">
    <span class="chip">${esc(NOMS[s.fonction]||s.fonction)}</span>
    <span class="fr">${esc((s.fr.length?s.fr.join(' '):(s.glose||'—')))}</span>
    <span class="lc">${esc(s.lc.join(' ')||'(rien : porté par le verbe)')}</span>
    <span class="ex">${esc(s.ex||'')}</span></div>`).join('');
}
function allumer(e,on){
  const el=e.target.closest('[data-s]'); if(!el||!$('ana').contains(el)) return;
  document.querySelectorAll(`#ana [data-s="${el.dataset.s}"]`).forEach(x=>x.classList.toggle('on',on));
}
$('ana').addEventListener('mouseover',e=>allumer(e,true));
$('ana').addEventListener('mouseout',e=>allumer(e,false));
async function go(){
  const phrase=$('in').value.trim(); if(!phrase) return;
  $('go').disabled=true; $('etat').textContent='Traduction…';
  try{
    const r=await fetch('/api/traduire',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({phrase,sens:$('sens').value})}).then(x=>x.json());
    if(r.erreur) throw new Error(r.erreur);
    show(r); hist.unshift(r); renderHist(); $('etat').textContent='';
  }catch(e){ $('etat').innerHTML='<span class="err">'+esc(e.message)+'</span>'; }
  $('go').disabled=false;
}
function renderHist(){
  $('hist').innerHTML=hist.map((h,i)=>`<div data-i="${i}"><b>${esc(h.traduction)}</b><span>${esc(h.phrase)}</span></div>`).join('');
}
$('hist').addEventListener('click',e=>{const d=e.target.closest('[data-i]'); if(d) show(hist[+d.dataset.i]);});
$('go').addEventListener('click',go);
$('in').addEventListener('keydown',e=>{ if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();go();} });
$('play').addEventListener('click',async()=>{
  if(!cur) return; $('play').disabled=true; $('etat').textContent='Synthèse…';
  try{
    const r=await fetch('/api/son?t='+encodeURIComponent(cur.langue));
    if(!r.ok) throw new Error(await r.text());
    const url=URL.createObjectURL(await r.blob()); $('audio').src=url; await $('audio').play(); $('etat').textContent='';
  }catch(e){ $('etat').innerHTML='<span class="err">Son indisponible : '+esc(e.message)+'</span>'; }
  $('play').disabled=false;
});
$('copy').addEventListener('click',()=>navigator.clipboard?.writeText(cur?cur.traduction:'').catch(()=>{}));
}
</script></body></html>
"""


class Gestionnaire(BaseHTTPRequestHandler):
    tr = None

    def _envoyer(self, code, corps, type_="text/html; charset=utf-8"):
        if isinstance(corps, str):
            corps = corps.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", type_)
        self.send_header("Content-Length", str(len(corps)))
        self.end_headers()
        self.wfile.write(corps)

    def log_message(self, *args):
        pass

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/":
            return self._envoyer(200, PAGE)
        if url.path == "/atelier":
            chemin = os.path.join(RACINE, "web", "atelier.html")
            if not os.path.exists(chemin):
                return self._envoyer(404, "web/atelier.html introuvable : lance python outils/construire.py")
            return self._envoyer(200, open(chemin, encoding="utf-8").read())
        if url.path == "/api/son":
            texte = parse_qs(url.query).get("t", [""])[0].replace("«", "").replace("»", "")
            try:
                from langue.synth import dire
                sr, x = dire(texte)
                buf = io.BytesIO()
                wavfile.write(buf, sr, (np.clip(x, -1, 1) * 32767).astype(np.int16))
                return self._envoyer(200, buf.getvalue(), "audio/wav")
            except Exception as e:
                return self._envoyer(503, str(e), "text/plain; charset=utf-8")
        self._envoyer(404, "introuvable")

    def do_POST(self):
        if urlparse(self.path).path != "/api/traduire":
            return self._envoyer(404, "introuvable")
        try:
            n = int(self.headers.get("Content-Length", 0))
            corps = json.loads(self.rfile.read(n) or b"{}")
            phrase, sens = corps.get("phrase", ""), corps.get("sens", "auto")
            if sens == "inverse" or (sens == "auto" and inverse.est_dans_la_langue(phrase)):
                traduction, notes, glose = inverse.traduire(phrase)
                rep = {"phrase": phrase, "traduction": traduction, "notes": notes, "glose": glose,
                       "langue": phrase, "analyse": inverse.analyse(phrase)}
            else:
                with VERROU:
                    traduction, notes = self.tr.traduire(phrase)
                    analyse = self.tr.analyse()
                rep = {"phrase": phrase, "traduction": traduction, "notes": notes, "langue": traduction,
                       "analyse": analyse}
        except Exception as e:
            rep = {"erreur": f"{type(e).__name__} : {e}"}
        self._envoyer(200, json.dumps(rep, ensure_ascii=False), "application/json; charset=utf-8")


def main():
    args = sys.argv[1:]
    port = int(args[args.index("--port") + 1]) if "--port" in args else 8765
    print("Chargement du modèle français (quelques secondes)…")
    Gestionnaire.tr = Traducteur()
    serveur = ThreadingHTTPServer(("127.0.0.1", port), Gestionnaire)
    adresse = f"http://localhost:{port}"
    print(f"Traducteur prêt : {adresse}   (Ctrl + C pour arrêter)")
    if "--pas-de-navigateur" not in args:
        threading.Timer(0.5, lambda: webbrowser.open(adresse)).start()
    try:
        serveur.serve_forever()
    except KeyboardInterrupt:
        print("\nArrêt.")


if __name__ == "__main__":
    main()
