/* ===== audience layer: kid / adult / all — settings, accessibility, hints, DDA, daily, stats, parental gate, breaks, album ===== */
const AUD=G.aud||{id:'all'};
save.set=Object.assign({cb:false,big:false,voice:true,brk:20},save.set||{});
save.fl=save.fl||{};save.st=save.st||{p:0,w:0,best:0};save.daily=save.daily||{d:'',done:false,tries:0,st:0,streak:0,last:''};save.found=save.found||[];
let EASE=0,dailyMode=false,lastAct=performance.now(),hintOn=false,playMs=0,lastTick=performance.now(),handTimer=0;
const NUMW={tr:['sıfır','bir','iki','üç','dört','beş','altı','yedi','sekiz','dokuz'],en:['zero','one','two','three','four','five','six','seven','eight','nine']};
const AT={
 tr:{set:'Ayarlar',mus:'Müzik',vib:'Titreşim',lang:'Dil',langV:'Türkçe',cb:'Renk körü sembolleri',big:'Büyük yazı',voice:'Sesli övgü',brk:'Mola hatırlatıcı',off:'Kapalı',on:'Açık',min:n=>n+' dk',stats:'İstatistik',played:'Oynanan',won:'Kazanılan',ratio:'Başarı',best:'En iyi seri',dstr:'Günlük seri',close:'Kapat',
  gateT:'Ebeveyn kontrolü',gateX:w=>'Devam etmek için bu sayılara sırayla bas: '+w,wrong:'Olmadı, tekrar dene',brkT:'Mola zamanı!',brkX:'Çok güzel oynadın! Gözlerini dinlendir, biraz su iç, sonra kaldığımız yerden devam ederiz.',brkB:'Tamam',
  rescue:'Takıldın mı? Al sana yeni sırık!',newT:'Yeni simit buldun!',album:'Albüm',albumT:'Simit Albümü',albumX:(n,m)=>m+' simitten '+n+' tanesini buldun',
  dPlay:'Oyna',dDone:'Bugün tamam ✓',dWin:'Günün bölümü çözüldü!',share:'Sonucu paylaş',copied:'Panoya kopyalandı',tries:n=>n+'. denemede',dStreak:n=>'Seri: '+n+' gün',dX:'Herkes bugün aynı bölümü oynuyor. Çöz, sonucunu arkadaşlarınla paylaş. Yarın yenisi gelir.',dBest:'Bugünkü sonucun',
  praise:['Aferin!','Süper!','Harika!','Bravo!','Çok güzel!'],eased:'Biraz kolaylaştırdık, sen yaparsın!'},
 en:{set:'Settings',mus:'Music',vib:'Vibration',lang:'Language',langV:'English',cb:'Colorblind symbols',big:'Large text',voice:'Voice praise',brk:'Break reminder',off:'Off',on:'On',min:n=>n+' min',stats:'Stats',played:'Played',won:'Won',ratio:'Win rate',best:'Best streak',dstr:'Daily streak',close:'Close',
  gateT:'Grown-ups only',gateX:w=>'To continue, tap these numbers in order: '+w,wrong:'Not quite, try again',brkT:'Break time!',brkX:'You played so well! Rest your eyes, drink some water, and we will carry on later.',brkB:'OK',
  rescue:'Stuck? Here is a new pole!',newT:'New pastry found!',album:'Album',albumT:'Pastry Album',albumX:(n,m)=>'You found '+n+' of '+m+' pastries',
  dPlay:'Play',dDone:'Done today ✓',dWin:'Daily puzzle solved!',share:'Share result',copied:'Copied to clipboard',tries:n=>'try #'+n,dStreak:n=>'Streak: '+n+' days',dX:'Everyone plays the same level today. Solve it and share your result. A new one comes tomorrow.',dBest:'Your result today',
  praise:['Great job!','Super!','Awesome!','Well done!','Brilliant!'],eased:'We made it a bit easier, you got this!'}
};
const at=()=>AT[save.lang];
document.body.classList.add('aud-'+AUD.id);
function applySet(){document.body.classList.toggle('big',!!save.set.big)}applySet();

/* --- kids: no ad/analytics forwarding (Families policy), no rating prompt --- */
if(AUD.kid){try{Object.defineProperty(window,'AppAnalytics',{get:()=>undefined,set(){},configurable:false})}catch(e){}
  const _rp=ratePrompt;ratePrompt=function(cb){pendingRate=false;save.rated=true;cb()}}

/* --- colorblind symbols --- */
function cbSym(g,x,y,ci,r){
  g.save();g.translate(x,y);g.beginPath();const s=ci%8;
  if(s===0)g.arc(0,0,r*.85,0,7);
  else if(s===1){g.moveTo(0,-r);g.lineTo(r*.95,r*.7);g.lineTo(-r*.95,r*.7);g.closePath()}
  else if(s===2)g.rect(-r*.75,-r*.75,r*1.5,r*1.5);
  else if(s===3){g.moveTo(0,-r);g.lineTo(r*.85,0);g.lineTo(0,r);g.lineTo(-r*.85,0);g.closePath()}
  else if(s===4){for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,q=i%2?r*.45:r;g.lineTo(Math.cos(a)*q,Math.sin(a)*q)}g.closePath()}
  else if(s===5){g.moveTo(0,r*.85);g.bezierCurveTo(-r*1.3,-r*.1,-r*.6,-r*1.1,0,-r*.35);g.bezierCurveTo(r*.6,-r*1.1,r*1.3,-r*.1,0,r*.85)}
  else if(s===6){const w=r*.36;g.moveTo(-w,-r);g.lineTo(w,-r);g.lineTo(w,-w);g.lineTo(r,-w);g.lineTo(r,w);g.lineTo(w,w);g.lineTo(w,r);g.lineTo(-w,r);g.lineTo(-w,w);g.lineTo(-r,w);g.lineTo(-r,-w);g.lineTo(-w,-w);g.closePath()}
  else{for(let i=0;i<6;i++){const a=i*Math.PI/3;g.lineTo(Math.cos(a)*r*.9,Math.sin(a)*r*.9)}g.closePath()}
  g.lineJoin='round';g.lineWidth=Math.max(1.4,r*.42);g.strokeStyle='rgba(0,0,0,.62)';g.stroke();g.fillStyle='#fff';g.fill();g.restore();
}

/* --- adaptive difficulty + seeded daily + new-kind discovery --- */
function srand(a){return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const dayNum=()=>Math.floor((Date.now()-new Date().getTimezoneOffset()*6e4)/864e5);
const dIdx=()=>40+dayNum()%60;
const _gg=gameGen;gameGen=function(i){
  EASE=dailyMode?0:Math.min(2,Math.floor((save.fl[i]||0)/(AUD.adult?3:2)));
  const R=Math.random;if(dailyMode)Math.random=srand(dayNum()*7919+13);else if(!evMode)Math.random=srand((i+1)*104729+EASE*7+(G.seedBase||0)+((G.seedOff||[])[i]||0)*31337);
  try{_gg(i)}finally{Math.random=R}
  if(EASE&&!evMode)setTimeout(()=>toast(at().eased),900);
  if(AUD.album&&typeof poles!=='undefined'){const ks=[...new Set(poles.flatMap(p=>p.s.map(x=>x.t)))].filter(t=>t!==MYS),nw=ks.filter(t=>!save.found.includes(t));
    if(nw.length){const first=!save.found.length;save.found.push(...nw);store();if(!first)setTimeout(()=>newKindPop(nw),650)}}
};
const _onLose=onLose;onLose=function(left){if(dailyMode)save.daily.tries++;else save.fl[cur]=(save.fl[cur]||0)+1;store();_onLose(left);if(AUD.kid&&$('lStreak'))$('lStreak').textContent=''};
const _go=go;go=function(){save.st.p++;store();_go();lastAct=performance.now()};
const _wl=winLevel;winLevel=function(st){
  if(AUD.kid)st=Math.max(2,st);
  save.st.w++;delete save.fl[cur];
  if(dailyMode){dailyWin(st);return}
  _wl(st);save.st.best=Math.max(save.st.best,save.streak);store();praise(true);{const el=$('wCoins'),v=+el.textContent||0;if(v>0){el.textContent='0';setTimeout(()=>countUp(el,v),900)}}
};
const _hl=hudLvl;hudLvl=function(){if(dailyMode){const d=new Date();$('lvl').textContent=AUD.daily[save.lang]+' · '+d.getDate()+'.'+(d.getMonth()+1)}else _hl()};
const _om=openMap;openMap=function(){dailyMode=false;_om();sideBtns()};
const _sl=startLevel;startLevel=function(i){dailyMode=false;_sl(i)};
const _rt=retry;retry=function(){if(dailyMode){go()}else _rt()};

/* --- daily challenge --- */
const today=()=>dkey(Date.now());
function dailySync(){if(save.daily.d!==today()){const y=dkey(Date.now()-864e5);if(save.daily.last!==y&&save.daily.last!==today())save.daily.streak=0;save.daily.d=today();save.daily.done=false;save.daily.tries=0;save.daily.st=0;store()}}
function openDaily(){dailySync();const u=at(),D=save.daily;
  const html=D.done?`<div class="dRes">${'★'.repeat(D.st)}${'☆'.repeat(3-D.st)}<small>${u.tries(D.tries+1)} · ${u.dStreak(D.streak)}</small></div><button class="btn ghost" id="dShare">${u.share}</button>`:`<div class="dRes"><small>${u.dStreak(D.streak)}</small></div>`;
  popup(AUD.daily[save.lang],u.dX,html,D.done?u.close:u.dPlay,()=>{if(!D.done){dailyMode=true;evMode=false;cur=dIdx();G.overlays.concat(['map']).forEach(x=>show(x,false));go()}});
  if($('dShare'))$('dShare').onclick=shareDaily;
}
function dailyWin(st){
  state='win';buzz([25,40,25,40,60]);const D=save.daily,u=at();
  D.done=true;D.st=Math.max(D.st,st);D.streak=(D.last===dkey(Date.now()-864e5)?D.streak:0)+1;D.last=today();
  const bonus=80+st*20;save.coins+=bonus;earned+=bonus;store();
  $('wSub').textContent=u.dWin;$('wHood').innerHTML=`${u.tries(D.tries+1)} · ${u.dStreak(D.streak)}<br><button class="btn ghost" id="wShare" style="margin-top:8px">${u.share}</button>`;
  $('wShare').onclick=shareDaily;$('bNext').classList.add('hide');$('wRank').innerHTML='';$('wCoins').textContent=earned;
  $('wStars').innerHTML=[0,1,2].map(i=>`<b class="${i<st?'on':''}" style="animation-delay:${.25+i*.28}s">★</b>`).join('');
  SFX.win();setTimeout(()=>show('win',true),350);hud();track('daily_win',{st,tries:D.tries});
}
function shareDaily(){const D=save.daily,u=at(),d=new Date();
  const t=`${document.title} · ${AUD.daily[save.lang]} ${d.getDate()}.${d.getMonth()+1}.${d.getFullYear()}\n${'★'.repeat(D.st)}${'☆'.repeat(3-D.st)} · ${u.tries(D.tries+1)}\n${u.dStreak(D.streak)}`;
  track('daily_share',{});
  if(navigator.share)navigator.share({text:t}).catch(()=>{});else if(navigator.clipboard)navigator.clipboard.writeText(t).then(()=>toast(u.copied),()=>{});}

function praise(){}
/* --- kids: never lose — a free pole appears --- */
function kidRescue(){if(!AUD.noLose||typeof addPole!=='function')return false;if(!addPole())return false;state='play';snd(700,.1,'triangle',.1,1.5);setTimeout(()=>snd(940,.12,'triangle',.1),110);buzz(20);toast(at().rescue);hud();lastAct=performance.now();return true}

/* --- parental gate --- */
function gate(cb){if(!AUD.gate){cb();return}const u=at(),seq=[0,0,0].map(()=>1+Math.floor(Math.random()*9));let pos=0;
  popup(u.gateT,u.gateX(seq.map(n=>NUMW[save.lang][n]).join(', ')),`<div class="pad">${[1,2,3,4,5,6,7,8,9].map(n=>`<button data-n="${n}">${n}</button>`).join('')}</div><div id="gMsg"></div>`,u.close,()=>{});
  document.querySelectorAll('.pad button').forEach(b=>b.onclick=()=>{buzz(8);if(+b.dataset.n===seq[pos]){pos++;b.classList.add('ok');if(pos===3){show('pop',false);cb()}}else{pos=0;document.querySelectorAll('.pad button').forEach(x=>x.classList.remove('ok'));$('gMsg').textContent=u.wrong}});
}

/* --- settings panel --- */
function openSettings(){const u=at(),S_=save.set,row=(id,l,v)=>`<button class="setR" id="${id}"><span>${l}</span><b>${v}</b></button>`;
  let h=row('sMus',u.mus,save.music!==false?u.on:u.off)+row('sVib',u.vib,save.vib?u.on:u.off)+row('sLang',u.lang,u.langV)+row('sBig',u.big,S_.big?u.on:u.off);
  if(AUD.cb)h+=row('sCb',u.cb,S_.cb?u.on:u.off);
    if(AUD.brk)h+=row('sBrk',u.brk,S_.brk?u.min(S_.brk):u.off);
  if(AUD.stats){const st=save.st;h+=`<div class="stats"><h3>${u.stats}</h3><div><b>${st.p}</b><small>${u.played}</small></div><div><b>${st.w}</b><small>${u.won}</small></div><div><b>${st.p?Math.round(Math.min(1,st.w/st.p)*100):0}%</b><small>${u.ratio}</small></div><div><b>${st.best}</b><small>${u.best}</small></div>${AUD.daily?`<div><b>${save.daily.streak}</b><small>${u.dstr}</small></div>`:''}</div>`}
  popup(u.set,'',h,u.close,()=>{mapHud();progTexts()});$('popText').classList.add('hide');
  const re=()=>{openSettings()};
  $('sMus').onclick=()=>{$('bMus').click();re()};$('sVib').onclick=()=>{$('bVib').click();re()};$('sLang').onclick=()=>{$('bLang').click();re()};
  $('sBig').onclick=()=>{S_.big=!S_.big;store();applySet();re()};
  if($('sCb'))$('sCb').onclick=()=>{S_.cb=!S_.cb;store();re()};
  if($('sBrk'))$('sBrk').onclick=()=>{const o=[15,20,30,0];S_.brk=o[(o.indexOf(S_.brk)+1)%o.length];store();re()};
}
const _ps=popup;popup=function(...a){$('popText').classList.remove('hide');_ps(...a)};

/* --- album (kids) --- */
function ringThumb(t,dim){const c=document.createElement('canvas'),z=2;c.width=c.height=64*z;c.style.width=c.style.height='64px';const g=c.getContext('2d'),r=ringBake(t),s=r.back,sc=Math.min(60/s.w,60/s.h);
  if(dim)g.filter='brightness(0) opacity(.28)';for(const L of [r.back,r.front])g.drawImage(L,(64-s.w*sc)/2*z,(64-s.h*sc)/2*z,s.w*sc*z,s.h*sc*z);return c}
function newKindPop(nw){if(state!=='play')return;const t=nw[0],K=KIND[t];popup(at().newT,K[save.lang]||K.tr||'','<div id="nkArt" class="nk"></div>',ut().ok,()=>{});$('nkArt').appendChild(ringThumb(t));snd(880,.12,'triangle',.1);snd(1175,.16,'triangle',.1,0,.12);praise(true);if(nw.length>1)$('popBtn').onclick=()=>{show('pop',false);newKindPop(nw.slice(1))}}
function openAlbum(){const all=KIND.map((_,i)=>i).filter(i=>i!==MYS),u=at();
  popup(u.albumT,u.albumX(all.filter(i=>save.found.includes(i)).length,all.length),'<div class="album" id="albumG"></div>',u.close,()=>{});
  all.forEach(i=>{const f=save.found.includes(i),d=document.createElement('div');d.appendChild(ringThumb(i,!f));const s=document.createElement('small');s.textContent=f?(KIND[i][save.lang]||KIND[i].tr):'?';d.appendChild(s);$('albumG').appendChild(d)})}

/* --- map side buttons --- */
const GEAR='<svg viewBox="0 0 24 24"><path d="M12 8.5a3.5 3.5 0 1 0 0 7 3.5 3.5 0 0 0 0-7zm8.4 4.6.1-1.1-.1-1.1 2-1.6-2-3.4-2.4 1a8 8 0 0 0-1.9-1.1L15.8 2h-3.6l-.4 2.6a8 8 0 0 0-1.9 1.1l-2.4-1-2 3.4 2 1.6-.1 1.1.1 1.1-2 1.6 2 3.4 2.4-1a8 8 0 0 0 1.9 1.1l.4 2.6h3.6l.4-2.6a8 8 0 0 0 1.9-1.1l2.4 1 2-3.4z" fill="#cfd6e0"/></svg>';
const CUP='<svg viewBox="0 0 24 24"><path d="M5 7h12l-1.4 12a2 2 0 0 1-2 1.8H8.4a2 2 0 0 1-2-1.8z" fill="#f5c518"/><path d="M17 9h1.5a2.5 2.5 0 0 1 0 5H16.6" stroke="#f5c518" stroke-width="2" fill="none"/><path d="M8 4c0-1 1-1 1-2M11 4c0-1 1-1 1-2M14 4c0-1 1-1 1-2" stroke="#fff" stroke-width="1.4" fill="none" stroke-linecap="round"/></svg>';
const BOOK='<svg viewBox="0 0 24 24"><rect x="4" y="3" width="16" height="18" rx="3" fill="#e8423b"/><rect x="6" y="5" width="12" height="14" rx="2" fill="#fff3d6"/><circle cx="12" cy="12" r="4" fill="none" stroke="#c98a3a" stroke-width="2.6"/></svg>';
$('mapSide').insertAdjacentHTML('beforeend',(AUD.daily?`<button class="side" id="dBtn">${CUP}<b id="dBtnT"></b><small id="dBtnS"></small></button>`:'')+(AUD.album?`<button class="side" id="aBtn">${BOOK}<b id="aBtnT"></b></button>`:'')+`<button class="side" id="setBtn">${GEAR}<b id="setBtnT"></b></button>`);
function sideBtns(){const u=at();$('setBtnT').textContent=u.set;if($('aBtnT'))$('aBtnT').textContent=u.album;
  if($('dBtn')){dailySync();$('dBtnT').textContent=AUD.daily[save.lang].split(' ').pop();$('dBtnS').textContent=save.daily.done?'✓':'🔥'+save.daily.streak;$('dBtn').classList.toggle('ready',!save.daily.done)}}
$('setBtn').onclick=()=>{unlock();buzz(10);gate(openSettings)};
if($('dBtn'))$('dBtn').onclick=()=>{unlock();buzz(10);openDaily()};
if($('aBtn'))$('aBtn').onclick=()=>{unlock();buzz(10);openAlbum()};
const _pt=progTexts;progTexts=function(){_pt();sideBtns()};

/* --- idle hint hand --- */
document.body.insertAdjacentHTML('beforeend','<div id="hand" class="hide"><svg viewBox="0 0 64 64"><path d="M24 30V10a5 5 0 0 1 10 0v16l2-.4a5 5 0 0 1 6 3.3l.2.7a5 5 0 0 1 6 3.4l.3 1a5 5 0 0 1 6.5 4.6V48c0 8-6 14-14 14h-6c-5 0-9-2.5-11.5-6.5L14 43a5 5 0 0 1 8.4-5.4L24 40z" fill="#fff" stroke="#1a1f28" stroke-width="3" stroke-linejoin="round"/></svg></div>');
function handAt(p){const r=cv.getBoundingClientRect(),h=$('hand');h.style.left=(r.left+p.x*r.width/W)+'px';h.style.top=(r.top+p.y*r.height/H)+'px'}
function showHint(h){hintOn=true;show('hand',true);handAt(h.a);clearInterval(handTimer);if(h.b){let f=0;handTimer=setInterval(()=>{f^=1;handAt(f?h.b:h.a)},950)}track('hint_idle',{lvl:cur})}
function hideHint(){if(!hintOn)return;hintOn=false;show('hand',false);clearInterval(handTimer)}
cv.addEventListener('pointerdown',()=>{lastAct=performance.now();hideHint()},true);
setInterval(()=>{const now=performance.now(),dt=now-lastTick;lastTick=now;
  const playing=state==='play'&&!document.hidden&&$('pop').classList.contains('hide');
  if(!playing){if(state!=='play')hideHint();lastAct=Math.max(lastAct,now-((AUD.hint||3.5)*1000-2500));return}
  const hA=(!evMode&&!dailyMode&&cur<3)?3.5:AUD.hint;if(hA&&!hintOn&&G.hint&&now-lastAct>hA*1000){const h=G.hint();if(h)showHint(h);else lastAct=now}
  if(AUD.brk&&save.set.brk){playMs+=dt;if(playMs>save.set.brk*6e4){playMs=0;const u=at();popup(u.brkT,u.brkX,'',u.brkB,()=>{lastAct=performance.now()},'<div class="brkArt">🧃</div>');track('break_shown',{})}}
},400);

/* --- pause audio when backgrounded --- */
document.addEventListener('visibilitychange',()=>{try{if(typeof AC!=='undefined'&&AC){document.hidden?AC.suspend():AC.resume()}}catch(e){}});
sideBtns();

/* --- visual rule demos: item tries wrong target (✗), then right target (✓) --- */
function bl(g,c,x,y,s=1){if(c)g.drawImage(c,x-c.w*s/2,y-c.h*s/2,c.w*s,c.h*s)}
function dArc(a,b,u,lift=46){return{x:a.x+(b.x-a.x)*u,y:a.y+(b.y-a.y)*u-Math.sin(u*Math.PI)*lift}}
function dEase(t){return t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2}
function dMark(g,x,y,ok,k){const s=k<.6?k/.6*1.25:1.25-(k-.6)/.4*.25;g.save();g.translate(x,y);g.scale(s,s);g.beginPath();g.arc(0,0,15,0,7);g.fillStyle=ok?'#2fb36b':'#e8423b';g.fill();g.lineWidth=3;g.strokeStyle='#fff';g.stroke();
  g.lineWidth=4.2;g.lineCap='round';g.beginPath();if(ok){g.moveTo(-7,0);g.lineTo(-2,6);g.lineTo(8,-6)}else{g.moveTo(-6,-6);g.lineTo(6,6);g.moveTo(6,-6);g.lineTo(-6,6)}g.stroke();g.restore()}
function dTap(g,x,y,k){g.save();g.globalAlpha=1-k;g.strokeStyle='#fff';g.lineWidth=3;g.beginPath();g.arc(x,y,8+k*26,0,7);g.stroke();g.globalAlpha=1;
  g.translate(x+6,y+10-(1-k)*6);g.scale(.42,.42);g.fillStyle='#fff';g.strokeStyle='#1a1f28';g.lineWidth=5;g.lineJoin='round';const P=new Path2D('M0 20V0a5 5 0 0 1 10 0v16l2-.4a5 5 0 0 1 6 3.3l.2.7a5 5 0 0 1 6 3.4l.3 1a5 5 0 0 1 6.5 4.6V38c0 8-6 14-14 14h-6c-5 0-9-2.5-11.5-6.5L-10 33a5 5 0 0 1 8.4-5.4L0 30z');g.fill(P);g.stroke(P);g.restore()}
function dSpark(g,x,y,k){g.save();for(let i=0;i<8;i++){const a=i*Math.PI/4+k,r=10+k*30;g.globalAlpha=Math.max(0,1-k);g.fillStyle=i%2?'#ffd35a':'#fff';g.beginPath();g.arc(x+Math.cos(a)*r,y+Math.sin(a)*r,3*(1-k)+1,0,7);g.fill()}g.restore()}
function showDemo(key){const mk=G.demos&&G.demos[key];if(!mk)return;let sp;try{sp=mk()}catch(e){return}
  const art=$('popArt');art.innerHTML='';const Wd=300,Hd=214,d=Math.min(3,window.devicePixelRatio||1),c=document.createElement('canvas');c.width=Wd*d;c.height=Hd*d;c.className='demo';art.appendChild(c);
  const g=c.getContext('2d'),t0=performance.now(),A={x:150,y:sp.ay||190},B={x:66,y:sp.ty||96},Gd={x:234,y:sp.ty||96},sl=sp.slot||[0,0];let lastBeat=-1;
  (function fr(){if(!c.isConnected||$('pop').classList.contains('hide'))return;const T=((performance.now()-t0)/1000)%4.8;
    g.setTransform(d,0,0,d,0,0);g.clearRect(0,0,Wd,Hd);
    if(sp.custom){sp.custom(g,T);requestAnimationFrame(fr);return}
    const bS={x:B.x+sl[0],y:B.y+sl[1]},gS={x:Gd.x+sl[0],y:Gd.y+sl[1]};let p=A,tap=-1,bm=0,gm=0;
    if(T<.55){tap=T/.55}else if(T<1.35)p=dArc(A,bS,dEase((T-.55)/.8));else if(T<1.95){const k=(T-1.35)/.6;p={x:bS.x+Math.sin(k*28)*6*(1-k),y:bS.y};bm=k}
    else if(T<2.45){const u=dEase((T-1.95)/.5);p=dArc(bS,A,u,20);bm=1-u*.0}else if(T<2.95){tap=(T-2.45)/.5}else if(T<3.7)p=dArc(A,gS,dEase((T-2.95)/.75));else{p=gS;gm=Math.min(1,(T-3.7)/.3)}
    const beat=T<1.4?0:T<3.7?1:2;if(beat!==lastBeat){lastBeat=beat}
    sp.bad(g,B.x,B.y);sp.good(g,Gd.x,Gd.y,gm>0);
    if(T>=2.45&&T<2.95)bm=1;
    sp.item(g,p.x,p.y,gm>0);
    if(tap>=0)dTap(g,A.x,A.y,tap);
    if(bm>0&&T<2.95)dMark(g,B.x+30,B.y-(sp.mh||52),false,Math.min(1,bm*2));
    if(gm>0){dMark(g,Gd.x+30,Gd.y-(sp.mh||52),true,gm);dSpark(g,gS.x,gS.y,Math.min(1,(T-3.7)/.8))}
    requestAnimationFrame(fr)})();
}
