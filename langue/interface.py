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
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

import numpy as np
from scipy.io import wavfile

from langue.traducteur import Traducteur
from langue import inverse
from langue.decomposer import decomposer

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

details.sub{margin-top:8px;border:1px dashed var(--f-subordonnee);border-radius:12px;padding:8px 10px;background:var(--bg)}
details.sub>summary{cursor:pointer;font-weight:700;color:var(--f-subordonnee);min-height:32px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
details.sub .apercu{font-weight:400;color:var(--mute);font-family:ui-monospace,Consolas,monospace}
details.sub .case{background:transparent}
/* onglets */
.onglets{display:flex;gap:8px;margin:0 0 18px;border-bottom:1px solid var(--line)}
.onglets button{background:transparent;color:var(--mute);border-radius:10px 10px 0 0;border-bottom:3px solid transparent}
.onglets button[aria-selected="true"]{color:var(--ink);border-bottom-color:var(--band)}
/* constructeur */
.cases{display:grid;gap:10px}
.case{border:1px solid var(--line);border-left:5px solid var(--c);border-radius:12px;padding:12px 14px;background:color-mix(in srgb,var(--c) 5%,transparent)}
.case>h3{margin:0 0 8px;font-size:15px;display:flex;gap:8px;align-items:baseline;flex-wrap:wrap}
.case>h3 .n{display:inline-grid;place-items:center;width:22px;height:22px;border-radius:50%;background:var(--c);color:#fff;font-size:12px}
.case>h3 small{color:var(--mute);font-weight:400}
.rangee{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:6px 0}
.rangee label{font-size:13px;color:var(--mute)}
.seg2{display:inline-flex;flex-wrap:wrap;border:1px solid var(--line);border-radius:10px;overflow:hidden}
.seg2 button{background:transparent;color:var(--ink);border-radius:0;min-height:38px;padding:0 12px;font-weight:500;border-right:1px solid var(--line)}
.seg2 button:last-child{border-right:0}
.seg2 button[aria-pressed="true"]{background:var(--c,var(--band));color:#fff}
.champ{font:inherit;min-height:38px;padding:0 10px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--ink);min-width:0;width:min(220px,100%)}
.grille{display:grid;grid-template-columns:auto repeat(3,minmax(0,1fr));gap:4px;max-width:520px;font-size:13px}
.grille span{color:var(--mute);align-self:center}
.grille button{min-height:36px;padding:0 6px;background:transparent;color:var(--ink);border:1px solid var(--line);font-weight:500}
.grille button[aria-pressed="true"]{background:var(--c);color:#fff;border-color:var(--c)}
.frise{position:relative;height:96px;margin:10px 4px 4px;user-select:none}
.frise .axe{position:absolute;left:0;right:0;top:48px;height:3px;background:var(--line)}
.frise .zone{position:absolute;top:0;bottom:0;width:33.33%;cursor:pointer;border-radius:10px}
.frise .zone:hover{background:color-mix(in srgb,var(--c) 8%,transparent)}
.frise .zone b{position:absolute;bottom:2px;left:0;right:0;text-align:center;font-size:13px;color:var(--mute);font-weight:600}
.frise .zone.choisie b{color:var(--ink)}
.frise .ref,.frise .act{position:absolute;transform:translateX(-50%);transition:left .2s}
.frise .ref{top:2px;font-size:13px;color:var(--mute);text-align:center;white-space:nowrap}
.frise .act{top:36px;width:26px;height:26px;border-radius:50%;background:var(--c);box-shadow:0 0 0 4px var(--bg)}
.frise .fleche{position:absolute;top:49px;height:0;border-top:3px dashed var(--c);transition:all .2s}
.pict{font-family:ui-monospace,Consolas,monospace;letter-spacing:-1px}
.sortie{position:sticky;bottom:0;margin-top:16px;background:var(--card);border-radius:14px;padding:14px 16px;box-shadow:0 -6px 18px rgb(0 0 0/.08)}
.sortie .res{font-size:clamp(20px,3vw,28px)}
.sortie .fr{margin-top:4px;font-size:17px}
.explique{color:var(--mute);font-size:14px;margin-top:6px}
.err{color:var(--warn)}
@media (prefers-color-scheme:dark){mark.seg{background:color-mix(in srgb,var(--c) 30%,transparent)}}
</style></head><body>
<header><h1>Traducteur</h1><p>Français ↔ langue construite. Le sens est détecté tout seul. Analyse du français par spaCy, traduction par les règles de la spécification, voix par espeak-ng. Tout tourne sur ton ordinateur.</p></header>
<main>
<nav class="onglets" role="tablist">
  <button role="tab" id="o-trad" aria-selected="true">Traduire</button>
  <button role="tab" id="o-cons" aria-selected="false">Construire</button>
  <a class="btn ghost" href="/exemples" target="_blank" style="margin-left:auto;border:0;color:var(--mute)">Exemples ↗</a>
</nav>
<section id="tab-cons" hidden>
  <p class="hint">Les cases sont dans l'ordre de la langue : on ne peut pas se tromper d'ordre. Remplis celles dont tu as besoin, laisse les autres vides. La phrase se construit en bas au fur et à mesure.</p>
  <div class="case" style="--c:var(--f-phrase);margin-bottom:12px"><h3>Décomposer une phrase<small>colle une phrase de la langue : les cases se remplissent avec ses réglages</small></h3>
    <div class="rangee"><input class="champ" id="c-import" style="flex:1;width:auto;min-width:200px" placeholder="ex. hi ǃ lermite KOwe-ka mami-fa losi SUje-pa-ni-wi" aria-label="Phrase à décomposer"><button type="button" class="ghost" id="c-decomp">Décomposer</button></div>
    <div class="explique" id="c-notes"></div></div>
  <div class="cases" id="cases"></div>
  <div class="sortie" aria-live="polite">
    <div class="res" id="c-res">—</div>
    <div class="fr" id="c-fr"></div>
    <div class="explique" id="c-ex"></div>
    <div class="bar"><button class="play" id="c-play">▶ Écouter</button><button class="ghost" id="c-copy">Copier</button><button class="ghost" id="c-vers">Analyser dans Traduire</button></div>
    <audio id="c-audio"></audio>
  </div>
</section>
<section id="tab-trad">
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
  <div class="bar"><button class="play" id="play">▶ Écouter</button><a class="btn ghost" id="dec" target="_blank">Décoder dans l'atelier</a><button class="ghost" id="copy">Copier</button><button class="ghost" id="vers-cons">Ouvrir dans Construire</button></div>
  <audio id="audio"></audio>
</div>
<h2>Historique</h2><div class="hist" id="hist"><span class="hint">Les traductions de la session s'affichent ici.</span></div>
</section>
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
  window.derniereLangue=r.langue;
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
$('vers-cons').addEventListener('click',()=>{ if(window.derniereLangue&&window.ouvrirDansConstruire) window.ouvrirDansConstruire(window.derniereLangue); });
$('copy').addEventListener('click',()=>navigator.clipboard?.writeText(cur?cur.traduction:'').catch(()=>{}));
}
</script>
<script>
{
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
// ------------------------------------------------------------ onglets
function onglet(cons){
  $('o-trad').setAttribute('aria-selected',!cons); $('o-cons').setAttribute('aria-selected',cons);
  $('tab-trad').hidden=cons; $('tab-cons').hidden=!cons;
  try{localStorage.setItem('onglet',cons?'cons':'trad')}catch(e){}
}
$('o-trad').onclick=()=>onglet(false); $('o-cons').onclick=()=>onglet(true);
try{ if(localStorage.getItem('onglet')==='cons') onglet(true); }catch(e){}
if(location.hash==='#construire') onglet(true);

// ------------------------------------------------------------ grilles de la spécification
const PRONOMS=[['moi','ripa'],['toi','ruta'],['lui','raka'],['elle','rexa'],['ça','roŋa'],['nous','ripi'],
  ['vous','ruti'],['eux','raki'],['elles','rexi'],['on','raku']];
const POSS=[['—',''],['mon / ma','ripa'],['ton / ta','ruta'],['son (à lui)','raka'],['son (à elle)','rexa'],
  ['notre','ripi'],['votre','ruti'],['leur','raki'],['un nom… (de X)','NOM']];
// chemin « lieu.possNom » -> l'objet correspondant dans la proposition
const sousObjet=(P,s)=>s?s.split('.').reduce((o,k)=>o[k]||(o[k]=nomVide()),P):P;
const NOMBRES=[['a','un seul'],['e','deux (duel)'],['i','plusieurs'],['o','non comptable'],['u','en général']];
const PERSONNES=[['je','pa'],['tu','ta'],['il / elle / ça',null],['nous','pi'],['nous (avec toi)','po'],['vous','ti'],
  ['vous (politesse)','sa'],['ils','ki'],['elles','xi'],['on','ku'],['un nom…','NOM']];
const PRO_DE_C={pa:'ripa',ta:'ruta',pi:'ripi',po:'ripo',ti:'ruti',sa:'rusa',ki:'raki',xi:'rexi',ku:'raku'};
const PRO3=[['raka','lui'],['rexa','elle'],['roŋa','ça']];
const ANT=[['avant'],['pile'],['après']];
const ASPECTS=[['a','neutre','·'],['i','perfectif (une fois, fini)','●'],['e','en cours','━━'],['o','accompli (résultat)','●→'],['u','habituel','· · ·']];
const EVID=[['w','constaté (je l\'ai vu)'],['l','ouï-dire (paraît-il)'],['j','déduit (apparemment)']];
const MODES=[['a','réel'],['e','hypothétique (si…)'],['i','souhaité'],['o','possible (pouvoir)'],['u','obligatoire (devoir)']];
const NEGS=[['','—'],['ʔa','pas'],['ʔe','pas encore'],['ʔi','pas du tout'],['ʔo','ne… plus'],['ʔu','jamais']];
const PARTS=[['','—'],['ǀa','se mettre à'],['ǀe','continuer à'],['ǀi','finir de'],['ǀo','arrêter de'],['ǀu','recommencer à'],
  ['ǁa','faire faire (causatif)'],['ǁe','l\'un l\'autre (réciproque)']];
const TYPES=[['','affirmation'],['ha','question ?'],['he','ordre !'],['hi','exclamation !']];
const LIEUX=[['p','t','k'],['f','s','x'],['m','n','ŋ']];
const MOUV=['on y est','on y va','on en vient'], PLACE=['dedans','dessus / à','près de / chez'];
// propositions enchâssées : comment on les ouvre et les ferme
const SUBS={
  quand:{titre:'« quand… »',ouvre:true,fin:['nipa-ta'],ex:'ʘ + proposition + nipa-ta (« au temps où »), placée en tête'},
  si:{titre:'« si… »',ouvre:false,fin:[','],ex:'aucun mot : le verbe de la condition prend le mode hypothétique -we ; une virgule la sépare'},
  que:{titre:'« que… »',ouvre:true,fin:['pali-la'],ex:'ʘ + proposition + pali-la (« la chose que… »), à la place de l\'objet'},
  parce:{titre:'« parce que… »',ouvre:true,fin:['malu',','],ex:'ʘ + proposition + malu : la cause vient en premier, en tête de phrase'},
  pour:{titre:'« pour… »',ouvre:true,fin:['miki'],ex:'ʘ + proposition + miki, placée juste avant le verbe comme une postposition'},
  rel:{titre:'relative (qui / que…)',ouvre:true,fin:[],ex:'ʘ + proposition, placée avant le nom comme une grande épithète ; le mot qui suit prend l\'accent. Laisse vide la case du nom décrit : « le chat qui dort » → pas de sujet, « le fruit que je mange » → pas d\'objet.'}};
const sorteDe=cle=>cle.startsWith('rel_')?'rel':cle;
const PROF_MAX=2;   // une proposition peut en contenir une autre, pas plus (lisibilité)

function nomVide(){return {mot:'',nb:'a',un:false,poss:'',epi:'',propre:false,nom:'',cat:'lama'};}
// noms propres : ǃ + le nom tel qu'on l'écrit (en API) + un mot de catégorie qui porte la trame et l'accent
const CATS=[['lama','personne'],['lomu','ville'],['kowe','village'],['nuka','pays, région'],['kime','rivière'],['kisu','montagne'],
  ['jimi','animal'],['pali','autre chose']];
function propVide(){return {type:'',pers:'pa',insiste:false,pro3:'raka',sujet:nomVide(),temps:nomVide(),
  lieu:{...nomVide(),role:'p'},objet:nomVide(),neg:'',adv:'',verbe:'',ref:1,ant:1,asp:'a',evid:'w',mode:'a',part:'',
  tempsMode:'nom',objetMode:'nom',causeMode:'',sub:{},ferme:false};}
let LEX={}, etat=propVide();
function prop(chemin){ return chemin?chemin.split('.').reduce((p,k)=>p.sub[k]||(p.sub[k]=propVide()),etat):etat; }

// ------------------------------------------------------------ fabrication des mots
const acc=w=>w&&/^[a-zŋ]/.test(w)?w.slice(0,2).toUpperCase()+w.slice(2):w;
function entree(mot){ return LEX[(mot||'').trim().toLowerCase()]; }
// ordre devant le nom (spécification) : possesseur, relatives et épithètes, nombre, nom
function possesseur(n,f){
  if(n.poss==='NOM') return groupe(n.possNom||(n.possNom=nomVide()),'k',f).out;   // « ǃ lermite KOwe-ka mami »
  return n.poss?[[n.poss+'-ka',f]]:[];
}
function groupe(n,role,f,rel){
  if(n.propre){
    const nom=n.nom.trim().toLowerCase(); if(!nom) return {out:[],err:''};
    const out=possesseur(n,f); if(rel&&rel.length) out.push(...rel);
    return {out:out.concat([['ǃ',f],...nom.split(/\s+/).map(w=>[w,f]),[acc(n.cat+'-'+role+'a'),f]]),err:''};
  }
  if(!n.mot.trim()) return {out:[],err:''};
  const e=entree(n.mot); if(!e) return {out:[],err:`« ${n.mot} » n'est pas dans le lexique`};
  if(e.c==='pronom') return {out:[[e.r[0]+'-'+role+'a',f]],err:''};
  const out=possesseur(n,f);
  if(rel&&rel.length) out.push(...rel);
  let epi=[]; if(n.epi.trim()){ const q=entree(n.epi); if(q) epi=q.r; else return {out:[],err:`« ${n.epi} » n'est pas dans le lexique`}; }
  out.push(...epi.map(w=>[w,f]));
  const suite=[]; if(n.un&&n.nb==='a') suite.push('ve');
  const mods=e.r.slice(0,-1).filter(x=>!/^[ǀǁ]/.test(x)), tete=e.r[e.r.length-1];
  suite.push(...mods, tete+'-'+role+n.nb);
  if(epi.length||(rel&&rel.length)) suite[0]=acc(suite[0]);           // accent après une épithète ou une relative
  if(mods.length) suite[suite.length-1]=acc(suite[suite.length-1]);   // tête d'un composé accentuée
  return {out:out.concat(suite.map(w=>[w,f])),err:''};
}
function trameA(P){ return [['p','t','k'],['f','s','x'],['m','n','ŋ']][[1,0,2][P.ant]][P.ref]+P.asp; }
function personneC(P){
  if(P.pers!=='NOM') return P.pers;
  const e=entree(P.sujet.mot), nb=P.sujet.nb;
  if(nb==='a'||nb==='o') return null;
  if(nb==='u') return 'ku';
  return e&&e.g==='f'?'xi':'ki';
}
const texte=out=>out.map(([w])=>w).join(' ').replace(/ ,/g,',');
function construire(P,sorte){
  const out=[], err=[], ex=[];
  const aj=(f,mots)=>mots.forEach(w=>out.push([w,f]));
  const pre=sorte?`dans la proposition ${SUBS[sorte].titre} : `:'';
  const fusion=r=>{ out.push(...r.out); err.push(...r.err); ex.push(...r.ex); };
  const nom=(cle,role,f)=>{                // groupe nominal, avec sa relative éventuelle
    let rel=null;
    if(P[cle].rel){ const r=construire(P.sub['rel_'+cle]||(P.sub['rel_'+cle]=propVide()),'rel'); rel=r.out; err.push(...r.err); ex.push(...r.ex); }
    const g=groupe(P[cle],role,f,rel); out.push(...g.out); if(g.err) err.push(pre+g.err);
  };
  if(!sorte&&P.type) aj('phrase',[P.type]);
  if(P.causeMode==='parce') fusion(construire(P.sub.parce||(P.sub.parce=propVide()),'parce'));
  if(P.tempsMode!=='nom') fusion(construire(P.sub[P.tempsMode]||(P.sub[P.tempsMode]=propVide()),P.tempsMode));
  if(P.pers==='NOM') nom('sujet','w','sujet');
  else if(P.insiste) aj('sujet',[(P.pers?PRO_DE_C[P.pers]:P.pro3)+'-wa']);
  if(P.tempsMode==='nom') nom('temps','t','temps');
  nom('lieu',P.lieu.role,'lieu');
  if(P.objetMode==='que') fusion(construire(P.sub.que||(P.sub.que=propVide()),'que'));
  else nom('objet','l','objet');
  if(P.causeMode==='pour') fusion(construire(P.sub.pour||(P.sub.pour=propVide()),'pour'));
  if(P.neg) aj('négation',[P.neg]);
  let adv=[]; if(P.adv.trim()){ const q=entree(P.adv); if(q) adv=q.r; else err.push(pre+`« ${P.adv} » n'est pas dans le lexique`); }
  aj('adverbe',adv);
  const v=entree(P.verbe);
  if(!P.verbe.trim()) err.push(pre+'choisis un verbe');
  else if(!v) err.push(pre+`« ${P.verbe} » n'est pas dans le lexique`);
  else{
    const parts=v.r.filter(x=>/^[ǀǁ]/.test(x)), racs=v.r.filter(x=>!/^[ǀǁ]/.test(x));
    const mods=racs.slice(0,-1), rac=racs[racs.length-1];
    const mode=sorte==='si'?'e':P.mode;
    const C=personneC(P), A=trameA(P), Bt=P.evid+mode;
    let mot=rac+(C?'-'+C:'n')+(A!=='ta'?'-'+A:'')+(Bt!=='wa'?'-'+Bt:'');
    if(mods.length||adv.length) mot=acc(mot);
    aj('verbe',mods); aj('verbe',[mot]);
    aj('verbe',parts.concat(P.part&&!parts.includes(P.part)?[P.part]:[]));
    const d=[`${rac} « ${v.fr} »`];
    d.push(C?`-${C} : ${PERSONNES.find(p=>p[1]===C)?.[0]||C}`:'-n : 3e personne du singulier');
    d.push(A==='ta'?'trame A omise (présent, aucun décalage, aspect neutre)':`-${A} : ${['passé','présent','futur'][P.ref]}, action ${P.ant===1?'pile sur':ANT[P.ant][0]} la référence, aspect ${ASPECTS.find(a=>a[0]===P.asp)[1]}`);
    d.push(Bt==='wa'?'trame B omise (constaté, réel)':`-${Bt} : ${EVID.find(e=>e[0]===P.evid)[1]}, ${MODES.find(m=>m[0]===mode)[1]}`);
    ex.push(pre+d.join(' · '));
  }
  if(!sorte&&P.type==='he'&&!['ta','ti','sa'].includes(personneC(P))) err.push('un ordre se donne à « tu » ou « vous » (case 2)');
  if(sorte){
    const s=SUBS[sorte];
    out.unshift(...(s.ouvre?[['ʘ','subordonnée']]:[]));
    out.push(...s.fin.map(w=>[w,'subordonnée']));
  }
  return {out,err,ex};
}

// ------------------------------------------------------------ rendu des cases
const C={phrase:'var(--f-phrase)',sujet:'var(--f-sujet)',temps:'var(--f-temps)',lieu:'var(--f-lieu)',objet:'var(--f-objet)',
  négation:'var(--f-negation)',adverbe:'var(--f-adverbe)',verbe:'var(--f-verbe)',subordonnée:'var(--f-subordonnee)'};
function boutons(ch,choix,val,cle,sous){
  return `<div class="seg2">${choix.map(([v,l,p])=>`<button type="button" data-p="${ch}" data-k="${cle}" ${sous?`data-sous="${sous}"`:''} data-v="${esc(v??'')}" aria-pressed="${(v??'')===(val??'')}" title="${esc(l)}">${p?`<span class="pict">${esc(p)}</span>&nbsp;`:''}${esc(l)}</button>`).join('')}</div>`;
}
function caseNom(ch,cle,titre,n,extra='',P=null,prof=0){
  const pron=!n.propre&&entree(n.mot)?.c==='pronom';
  const choix=`<div class="rangee">${boutons(ch,[['0','nom commun'],['1','nom propre']],n.propre?'1':'0','propre',cle)}</div>`;
  const rel=P&&!pron&&prof<PROF_MAX?`<div class="rangee"><label><input type="checkbox" data-p="${ch}" data-k="rel" data-sous="${cle}" ${n.rel?'checked':''}> décrire avec une relative (qui… / que…)</label></div>${n.rel?blocSub(P,ch,'rel_'+cle,prof):''}`:'';
  if(n.propre) return choix+`<div class="rangee"><input class="champ" data-p="${ch}" data-k="nom" data-sous="${cle}" value="${esc(n.nom)}" placeholder="le nom, écrit à ta façon (ex. matjø)" aria-label="${esc(titre)} : nom propre">
    <label>catégorie <select class="champ" data-p="${ch}" data-k="cat" data-sous="${cle}">${CATS.map(([v,l])=>`<option value="${v}" ${v===n.cat?'selected':''}>${esc(l)} (${v})</option>`).join('')}</select></label></div>
    <p class="hint">ǃ annonce le nom, puis le mot de catégorie porte la trame et l'accent.</p>${rel}${extra}`;
  return choix+`<div class="rangee"><input class="champ" list="dl-noms" data-p="${ch}" data-k="mot" data-sous="${cle}" value="${esc(n.mot)}" placeholder="nom (ex. fruit, maison)" aria-label="${esc(titre)} : nom">
    ${pron?'':`<label>possesseur <select class="champ" data-p="${ch}" data-k="poss" data-sous="${cle}">${POSS.map(([l,v])=>`<option value="${v}" ${v===n.poss?'selected':''}>${esc(l)}</option>`).join('')}</select></label>
    <input class="champ" list="dl-qual" data-p="${ch}" data-k="epi" data-sous="${cle}" value="${esc(n.epi)}" placeholder="qualité (ex. rouge)" aria-label="${esc(titre)} : épithète">`}</div>
    ${pron?'':`<div class="rangee">${boutons(ch,NOMBRES,n.nb,'nb',cle)}
      ${n.nb==='a'?`<label><input type="checkbox" data-p="${ch}" data-k="un" data-sous="${cle}" ${n.un?'checked':''}> « un » (ve)</label>`:''}</div>`}${n.poss==='NOM'?
      `<div class="sub" style="padding:8px 10px;margin-top:6px"><p class="hint" style="margin:0 0 4px">Possesseur (de qui, de quoi ?) : il prend -k et se place devant.</p>${caseNom(ch,cle+'.possNom','Possesseur',n.possNom||(n.possNom=nomVide()))}</div>`:''}${rel}${extra}`;
}
function frise(P,ch){
  const centre=[16.67,50,83.33][P.ref], dec=[-11,0,11][P.ant], act=centre+dec;
  return `<div class="frise" role="group" aria-label="Frise du temps">
    <div class="axe"></div>
    ${['passé','présent','futur'].map((t,i)=>`<div class="zone ${i===P.ref?'choisie':''}" style="left:${i*33.33}%" data-p="${ch}" data-k="ref" data-v="${i}" title="Placer la référence dans le ${t}"><b>${t}</b></div>`).join('')}
    <div class="fleche" style="left:${Math.min(centre,act)}%;width:${Math.abs(dec)}%"></div>
    <div class="ref" style="left:${centre}%">référence<br>▼</div>
    <div class="act" style="left:${act}%" title="l'action"></div>
  </div>
  <div class="rangee"><label>L'action est</label>${boutons(ch,ANT.map(([l],i)=>[String(i),l+' la référence']),String(P.ant),'ant')}</div>`;
}
function blocSub(P,ch,cle,prof){
  const sorte=sorteDe(cle), S=P.sub[cle]||(P.sub[cle]=propVide()), sc=(ch?ch+'.':'')+cle;
  return `<details class="sub" data-p="${sc}" ${S.ferme?'':'open'}>
    <summary>${esc(SUBS[sorte].titre)} <span class="apercu">${esc(texte(construire(S,sorte).out))}</span></summary>
    <p class="hint">${esc(SUBS[sorte].ex)}</p>${cases(S,sc,prof+1,sorte)}</details>`;
}
function cases(P,ch,prof,sorte){
  const choixTemps=[['nom','un moment']].concat(prof<PROF_MAX?[['quand','« quand… »'],['si','« si… »']]:[]);
  const choixObjet=[['nom','un nom']].concat(prof<PROF_MAX?[['que','« que… »']]:[]);
  const liste=[
    ...(prof===0?[['phrase','Type de phrase','particule en tête',boutons(ch,TYPES,P.type,'type')]]:[]),
    ['sujet','Qui fait l\'action ?','la personne est portée par le verbe ; un nom prend -w',
      boutons(ch,PERSONNES.map(([l,c])=>[c??'',l]),P.pers??'','pers')+(P.pers==='NOM'?caseNom(ch,'sujet','Sujet',P.sujet,'',P,prof):
      `<div class="rangee"><label><input type="checkbox" data-p="${ch}" data-k="insiste" ${P.insiste?'checked':''}> insister avec le pronom (moi, je… : r- + -wa)</label>
       ${P.insiste&&!P.pers?boutons(ch,PRO3,P.pro3,'pro3'):''}</div>`)],
    ['temps','Quand ?','facultatif · un nom de temps (-t), ou une proposition',
      (choixTemps.length>1?`<div class="rangee">${boutons(ch,choixTemps,P.tempsMode,'tempsMode')}</div>`:'')+
      (P.tempsMode==='nom'?caseNom(ch,'temps','Moment',P.temps,'',P,prof):blocSub(P,ch,P.tempsMode,prof))],
    ['lieu','Où ?','facultatif · la consonne dit le genre d\'endroit et le mouvement',caseNom(ch,'lieu','Lieu',P.lieu,
      `<div class="grille" style="margin-top:6px"><span></span>${PLACE.map(p=>`<span>${p}</span>`).join('')}${MOUV.map((m,i)=>`<span>${m}</span>${LIEUX[i].map(c=>`<button type="button" data-p="${ch}" data-k="role" data-v="${c}" aria-pressed="${P.lieu.role===c}">-${c}</button>`).join('')}`).join('')}<span>avec</span><button type="button" data-p="${ch}" data-k="role" data-v="j" aria-pressed="${P.lieu.role==='j'}">-j</button></div>`,P,prof)],
    ['objet','Quoi ? (objet)','facultatif · -l, juste avant le verbe ; ou « que… »',
      (choixObjet.length>1?`<div class="rangee">${boutons(ch,choixObjet,P.objetMode,'objetMode')}</div>`:'')+
      (P.objetMode==='nom'?caseNom(ch,'objet','Objet',P.objet,'',P,prof):blocSub(P,ch,'que',prof))],
    ...(prof<PROF_MAX?[['subordonnée','Pourquoi ?','facultatif · une cause (en tête de phrase) ou un but (avant le verbe)',
      `<div class="rangee">${boutons(ch,[['','—'],['parce','« parce que… »'],['pour','« pour… »']],P.causeMode,'causeMode')}</div>`+
      (P.causeMode?blocSub(P,ch,P.causeMode,prof):'')]]:[]),
    ['négation','Négation','juste devant le verbe',boutons(ch,NEGS,P.neg,'neg')],
    ['verbe','Verbe','racine + personne + temps + attitude',
      `<div class="rangee"><input class="champ" list="dl-verbes" data-p="${ch}" data-k="verbe" value="${esc(P.verbe)}" placeholder="verbe ou qualité (ex. manger, rouge)" aria-label="Verbe">
        <input class="champ" list="dl-qual" data-p="${ch}" data-k="adv" value="${esc(P.adv)}" placeholder="manière (ex. vite)" aria-label="Adverbe"></div>
      <h4 style="margin:10px 0 0;font-size:14px">Quand se passe l'action ? Clique sur la frise pour placer la référence.</h4>${frise(P,ch)}
      <div class="rangee"><label>Aspect</label>${boutons(ch,ASPECTS,P.asp,'asp')}</div>
      <div class="rangee"><label>Source</label>${boutons(ch,EVID,P.evid,'evid')}</div>
      ${sorte==='si'?'<p class="hint">Mode imposé : hypothétique (-e), c\'est ce qui fait la condition.</p>':`<div class="rangee"><label>Mode</label>${boutons(ch,MODES,P.mode,'mode')}</div>`}
      <div class="rangee"><label>Particule après le verbe</label>${boutons(ch,PARTS,P.part,'part')}</div>`],
  ];
  return `<div class="cases">${liste.map(([f,t,a,html],i)=>`<div class="case" style="--c:${C[f]}"><h3>${prof===0?`<span class="n">${i+1}</span>`:''}${esc(t)}<small>${esc(a)}</small></h3>${html}</div>`).join('')}</div>`;
}
function rendre(){ $('cases').innerHTML=cases(etat,'',0,null); sortie(); }
let minuteur=null, derniere='';
function sortie(){
  const {out,err,ex}=construire(etat,null);
  const phrase=texte(out);
  $('c-res').innerHTML=out.length?out.map(([w,f])=>w===','?',':` <mark class="seg" style="--c:${C[f]}" title="${esc(f)}">${esc(w)}</mark>`).join('').trim():'—';
  $('c-ex').innerHTML=(err.length?`<div class="err">${err.map(esc).join(' · ')}</div>`:'')+ex.map(esc).join('<br>');
  document.querySelectorAll('#cases details.sub').forEach(d=>{   // aperçu des propositions repliées
    const s=d.querySelector(':scope>summary .apercu'), sorte=sorteDe(d.dataset.p.split('.').pop());
    if(s) s.textContent=texte(construire(prop(d.dataset.p),sorte).out);
  });
  derniere=phrase;
  clearTimeout(minuteur);
  if(!phrase||err.length){ $('c-fr').textContent=''; return; }
  minuteur=setTimeout(async()=>{
    try{
      const r=await fetch('/api/traduire',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({phrase,sens:'inverse'})}).then(x=>x.json());
      if(phrase===derniere) $('c-fr').textContent=r.erreur?'':'→ '+r.traduction;
    }catch(e){}
  },250);
}
// ------------------------------------------------------------ événements
$('cases').addEventListener('click',e=>{
  const b=e.target.closest('[data-k]'); if(!b||b.tagName==='INPUT'||b.tagName==='SELECT') return;
  const P=prop(b.dataset.p||''), k=b.dataset.k, v=b.dataset.v, o=sousObjet(P,b.dataset.sous);
  if(k==='ref'||k==='ant') o[k]=+v; else if(k==='role') P.lieu.role=v; else if(k==='propre') o[k]=v==='1';
  else o[k]=(k==='pers'&&v==='')?null:v;
  rendre();
});
$('cases').addEventListener('change',e=>{
  const k=e.target.dataset.k; if(!k) return; const P=prop(e.target.dataset.p||''), o=sousObjet(P,e.target.dataset.sous);
  o[k]=e.target.type==='checkbox'?e.target.checked:e.target.value; rendre();
});
$('cases').addEventListener('input',e=>{
  const k=e.target.dataset.k; if(!k||e.target.tagName!=='INPUT'||e.target.type==='checkbox') return;
  const P=prop(e.target.dataset.p||''), o=sousObjet(P,e.target.dataset.sous); o[k]=e.target.value; sortie();
});
$('cases').addEventListener('toggle',e=>{ if(e.target.matches&&e.target.matches('details.sub')) prop(e.target.dataset.p).ferme=!e.target.open; },true);
$('c-play').onclick=async()=>{
  if(!derniere) return; $('c-play').disabled=true;
  try{ const r=await fetch('/api/son?t='+encodeURIComponent(derniere)); if(!r.ok) throw new Error(await r.text());
    $('c-audio').src=URL.createObjectURL(await r.blob()); await $('c-audio').play(); }
  catch(e){ $('c-ex').insertAdjacentHTML('afterbegin',`<div class="err">Son indisponible : ${esc(e.message)}</div>`); }
  $('c-play').disabled=false;
};
// ------------------------------------------------------------ l'inverse : phrase -> réglages
async function decomposer(phrase){
  phrase=(phrase||'').trim(); if(!phrase) return;
  $('c-import').value=phrase; $('c-notes').textContent='Décomposition…';
  try{
    const r=await fetch('/api/decomposer',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({phrase})}).then(x=>x.json());
    if(r.erreur) throw new Error(r.erreur);
    etat=r.etat; rendre();
    $('c-notes').innerHTML=r.notes.length?r.notes.map(n=>'⚠ '+esc(n)).join('<br>'):'Réglages retrouvés : chaque case montre ce qui a produit la phrase.';
    if(texte(construire(etat,null).out).replace(/\s+/g,' ')!==phrase.replace(/\s+/g,' '))
      $('c-notes').insertAdjacentHTML('beforeend','<br>La phrase reconstruite diffère un peu de l\'originale : compare-les en bas.');
  }catch(e){ $('c-notes').innerHTML='<span class="err">'+esc(e.message)+'</span>'; }
}
window.ouvrirDansConstruire=phrase=>{ onglet(true); if(Object.keys(LEX).length) decomposer(phrase); else window.phraseEnAttente=phrase; };
$('c-decomp').onclick=()=>decomposer($('c-import').value);
$('c-import').addEventListener('keydown',e=>{ if(e.key==='Enter'){ e.preventDefault(); decomposer($('c-import').value); } });
$('c-copy').onclick=()=>navigator.clipboard?.writeText(derniere).catch(()=>{});
$('c-vers').onclick=()=>{ if(!derniere) return; $('in').value=derniere; onglet(false); $('go').click(); };
// ------------------------------------------------------------ lexique
fetch('/api/lexique').then(r=>r.json()).then(liste=>{
  liste.forEach(e=>{ if(!LEX[e.fr]) LEX[e.fr]=e; });
  PRONOMS.forEach(([fr,r])=>{ LEX[fr]={fr,r:[r],c:'pronom'}; });
  const opt=f=>Object.values(LEX).filter(f).map(e=>`<option value="${esc(e.fr)}">`).join('');
  document.body.insertAdjacentHTML('beforeend',
    `<datalist id="dl-noms">${opt(e=>['nom','pronom','corrélatif'].includes(e.c))}</datalist>
     <datalist id="dl-verbes">${opt(e=>['verbe','qualité'].includes(e.c))}</datalist>
     <datalist id="dl-qual">${opt(e=>e.c==='qualité')}</datalist>`);
  etat.verbe='manger'; etat.objet.mot='fruit'; rendre();
  if(window.phraseEnAttente){ decomposer(window.phraseEnAttente); window.phraseEnAttente=null; }
}).catch(e=>{ $('cases').innerHTML='<p class="err">Lexique indisponible : '+esc(e.message)+'</p>'; });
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
        if url.path == "/exemples":
            chemin = os.path.join(RACINE, "web", "exemples.html")
            if not os.path.exists(chemin):
                return self._envoyer(404, "web/exemples.html introuvable : lance python outils/page_exemples.py")
            return self._envoyer(200, open(chemin, encoding="utf-8").read())
        if url.path == "/atelier":
            chemin = os.path.join(RACINE, "web", "atelier.html")
            if not os.path.exists(chemin):
                return self._envoyer(404, "web/atelier.html introuvable : lance python outils/construire.py")
            return self._envoyer(200, open(chemin, encoding="utf-8").read())
        if url.path == "/api/lexique":
            from langue.lexique import RACINES, COMPOSES, LEX
            liste = [{"fr": i["fr"], "r": [r], "c": i["classe"], "g": i.get("genre") or ""} for r, i in RACINES.items()]
            # tous les noms d'une racine (« rapide / vite », « route / rue ») sont utilisables
            liste += [{"fr": m, "r": [r], "c": RACINES[r]["classe"], "g": RACINES[r].get("genre") or ""}
                      for m, r in LEX.items() if m != RACINES[r]["fr"]]
            liste += [{"fr": m, "r": c["parties"], "c": c["classe"], "g": c.get("genre") or ""} for m, c in COMPOSES.items()]
            return self._envoyer(200, json.dumps(liste, ensure_ascii=False), "application/json; charset=utf-8")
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
        chemin = urlparse(self.path).path
        if chemin == "/api/decomposer":
            try:
                n = int(self.headers.get("Content-Length", 0))
                phrase = json.loads(self.rfile.read(n) or b"{}").get("phrase", "")
                etat, notes = decomposer(phrase)
                rep = {"etat": etat, "notes": notes}
            except Exception as e:
                rep = {"erreur": f"{type(e).__name__} : {e}"}
            return self._envoyer(200, json.dumps(rep, ensure_ascii=False), "application/json; charset=utf-8")
        if chemin != "/api/traduire":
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
    adresse = f"http://localhost:{port}" + ("/#construire" if "--construire" in args else "")
    try:                                   # déjà lancé (double-clic sur le raccourci) : on ouvre la page
        urllib.request.urlopen(f"http://localhost:{port}/api/lexique", timeout=1)
        print(f"Le traducteur tourne déjà : {adresse}")
        if "--pas-de-navigateur" not in args:
            webbrowser.open(adresse)
        return
    except Exception:
        pass
    print("Chargement du modèle français (quelques secondes)…")
    Gestionnaire.tr = Traducteur()
    serveur = ThreadingHTTPServer(("127.0.0.1", port), Gestionnaire)
    print(f"Traducteur prêt : {adresse}   (Ctrl + C pour arrêter)")
    if "--pas-de-navigateur" not in args:
        threading.Timer(0.5, lambda: webbrowser.open(adresse)).start()
    try:
        serveur.serve_forever()
    except KeyboardInterrupt:
        print("\nArrêt.")


if __name__ == "__main__":
    main()
