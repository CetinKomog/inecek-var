import json,re
import fr_map
def nb(x):
  if isinstance(x,str):
    for c in '!?:;':x=x.replace(' '+c,'\u00a0'+c)
    return x
  if isinstance(x,list):return [nb(i) for i in x]
  if isinstance(x,dict):return {k:nb(v) for k,v in x.items()}
  return x
def frjs():
  return r'''
/* ===== French locale installer: adds .fr next to every {tr,en} text, ranks, language detection ===== */
(function(){const S=%s,A=%s,F=%s,STOPS=%s;
 const trS=v=>S[v]!==undefined?S[v]:v;
 const trA=a=>{const k=JSON.stringify(a);return A[k]||a.map(x=>typeof x==='string'?trS(x):x)};
 const trF=f=>{const s=f.toString();if(F[s]){try{return eval('('+F[s]+')')}catch(e){}}return f};
 const frOf=e=>typeof e==='string'?trS(e):typeof e==='function'?trF(e):Array.isArray(e)?trA(e):(e&&typeof e==='object')?Object.fromEntries(Object.keys(e).map(k=>[k,frOf(e[k])])):e;
 const seen=new Set();
 const walk=(o,d)=>{if(!o||typeof o!=='object'||seen.has(o)||d>6)return;seen.add(o);
   if(Object.prototype.hasOwnProperty.call(o,'tr')&&Object.prototype.hasOwnProperty.call(o,'en')&&!Object.prototype.hasOwnProperty.call(o,'fr'))o.fr=frOf(o.en);
   for(const k in o){if(k==='en'||k==='tr'||k==='fr')continue;try{walk(o[k],d+1)}catch(e){}}};
 const R=[];try{R.push(T)}catch(e){}try{R.push(UT)}catch(e){}try{R.push(G)}catch(e){}try{R.push(AT)}catch(e){}try{R.push(AT2)}catch(e){}try{R.push(KIND)}catch(e){}try{R.push(NUMW)}catch(e){}
 R.forEach(r=>walk(r,0));
 try{T.tr.lang='🌐 Dil';T.en.lang='🌐 Language';T.fr.lang='🌐 Langue'}catch(e){}
 try{if(G.t&&G.t.fr)G.t.fr.stops=STOPS[G.t.en.stop]||G.t.fr.stop.toLowerCase()}catch(e){}
 try{G.ranks.forEach(r=>{if(r.length<4)r.push(trS(r[2]))})}catch(e){}
 if(!save.langSet){if(!save.lvl&&!save.pax)save.lang='tr';save.langSet=1;store()}
 if(!T[save.lang])save.lang='tr';
 try{const LB=$('bLang'),cyc=LB.onclick,PRE={tr:'fr',en:'tr',fr:'en'},NM=[['tr','🇹🇷  Türkçe'],['en','🇬🇧  English'],['fr','🇫🇷  Français']],TT={tr:'Dil',en:'Language',fr:'Langue'};
  const setL=l=>{if(l===save.lang)return;save.lang=PRE[l];cyc.call(LB)};
  window.langPick=after=>{popup('🌐 '+TT[save.lang],'',NM.map(([k,n])=>`<button class="setR" data-l="${k}"><span>${n}</span><b>${k===save.lang?'✓':''}</b></button>`).join(''),({tr:'Kapat',en:'Close',fr:'Fermer'})[save.lang],()=>{after&&after()});
   try{$('popText').classList.add('hide')}catch(e){}
   document.querySelectorAll('#pop [data-l]').forEach(b=>b.onclick=()=>{try{buzz(8)}catch(e){}setL(b.dataset.l);show('pop',false);after?after():0})};
  LB.onclick=()=>langPick();
  document.addEventListener('click',e=>{const r=e.target.closest&&e.target.closest('#sLang');if(!r)return;e.stopImmediatePropagation();e.preventDefault();langPick(()=>openSettings())},true);
 }catch(e){console.warn('langPick',e)}
})();
'''%(json.dumps(nb(fr_map.S),ensure_ascii=False),json.dumps({k:nb(v) for k,v in fr_map.A.items()},ensure_ascii=False),json.dumps(nb(fr_map.F),ensure_ascii=False),json.dumps(fr_map.STOPS,ensure_ascii=False))
TERN={"'Bölüm ':'Level '":"'Niveau '","'PERON ':'BAY '":"'QUAI '","'OTOBÜS':'CITY BUS'":"'BUS'","'MİDİBÜS':'MIDIBUS'":"'MIDIBUS'","'DURAK':'STOP'":"'ARRÊT'","'DOLMUŞ':'DOLMUS'":"'DOLMUŞ'","'BEKLEYENLER':'WAITING'":"'EN ATTENTE'","'+Peron':'+Bay'":"'+Quai'","'Test kaydını kopyala':'Copy playtest log'":"'Copier le journal de test'","'Test kaydı kopyalandı':'Playtest log copied'":"'Journal de test copié'"}
def post(s):
  for k,fr in TERN.items():
    a,b=k.split("':'");a=a+"'";b="'"+b
    s=s.replace("save.lang==='tr'?"+k,"({tr:%s,en:%s,fr:%s})[save.lang]"%(a,b,fr))
  s=s.replace("save.lang=save.lang==='tr'?'en':'tr'","save.lang=({tr:'en',en:'fr',fr:'tr'})[save.lang]||'tr'")
  s=s.replace("save.lang==='tr'?H_.sub:H_.en","save.lang==='tr'?H_.sub:(H_[save.lang]||H_.en)")
  s=s.replace("save.lang==='tr'?KIND[p.s[0].t].tr:KIND[p.s[0].t].en","(KIND[p.s[0].t][save.lang]||KIND[p.s[0].t].en)")
  s=s.replace("G.ranks[i][save.lang==='tr'?1:2]","G.ranks[i][({tr:1,en:2,fr:3})[save.lang]||2]")
  left=re.findall(r"save\.lang==='tr'\?[^;]{0,80}",s)
  return s,left
