/* ===== shared progression & meta: map, stars, chests, ranks, gift, combo, streak, event, shop, boosters, rating, analytics ===== */
const show=(id,on)=>{const e=$(id);if(e)e.classList.toggle('hide',!on)};
function mixHex(h,t,a){if(typeof h!=='string'||h[0]!=='#'||h.length!==7)return h;const p=i=>parseInt(h.slice(i,i+2),16),q=i=>parseInt(t.slice(i,i+2),16),f=i=>Math.round(p(i)+(q(i)-p(i))*a).toString(16).padStart(2,'0');return'#'+f(1)+f(3)+f(5)}
function duskTh(th){const t=JSON.parse(JSON.stringify(th));t.id+='n';for(const k of['sky','sea','ground'])if(Array.isArray(t[k]))t[k]=t[k].map((c,i)=>mixHex(c,i?'#e07a5a':'#2a1f5e',i?.35:.55));
  for(const k of['far','sil'])if(t[k])t[k]=mixHex(t[k],'#2a1f50',.3);if(t.sun)t.sun=[t.sun[0],t.sun[1]+30,'rgba(255,190,140,.85)','rgba(255,150,110,.4)'];
  if(t.cloth)t.cloth=[mixHex(t.cloth[0],'#1d3a8a',.45),t.cloth[1],t.cloth[2]==='check'?'tile':'check'];if(t.lot&&t.lot.c)t.lot={...t.lot,c:t.lot.c.map(c=>mixHex(c,'#2a2550',.25))};
  t.tint='rgba(70,50,140,.15)';if(!t.wx)t.wx='lantern';return t}
if(G.sub2&&G.hoods.length<12)G.hoods=G.hoods.flatMap((h,j)=>[h,{...h,sub:G.sub2[j][0],en:G.sub2[j][1],th:duskTh(h.th)}]);
function Dm(i){const X=G.dmax||29;return Math.min(X,Math.floor(X*Math.pow(Math.min(Math.max(i,0),119)/119,G.curve||.85)))}
function Dh(i){let m=Dm(i);if(i%5===4)m+=(4-m%5+5)%5;else{if(i%5===0&&i>9)m=Math.max(0,m-2);if(m%5===4)m--}return Math.min(29,Math.max(0,m))}
function firstM(k){for(let i=0;i<120;i++)if(Dm(i)>=k)return i;return 119}
if(G.remap){const rm=o=>Object.fromEntries(Object.entries(o||{}).map(([k,v])=>[+k?firstM(+k):0,v]));G.feat=rm(G.feat);G.demos=rm(G.demos)}
const PER_HOOD=10,MAXLV=G.hoods.length*PER_HOOD,EV_N=5;
const UT={
 tr:{playN:n=>'Oyna · '+G.t.tr.stop+' '+n,left:(n,h)=>h+' için '+n+' '+G.t.tr.stop.toLowerCase()+' kaldı',chestReady:G.t.tr.zone+' bitti! Sandığını aç.',pax:n=>'+'+n+' '+G.t.tr.verb,rankUp:r=>'Rütbe atladın: '+r+'!',toMap:'Haritaya dön',ok:'Anladım',claim:'Topla',chestT:h=>h+' tamamlandı!',chestX:h=>'Yeni '+G.t.tr.zone.toLowerCase()+' açıldı: '+h,giftT:'Günlük hediye',giftX:d=>'Seri: '+d+'. gün. Her gün gel, hediye büyüsün!',giftNo:'Yarın yeni hediye var.',hard:'ZOR',stopN:n=>G.t.tr.stop+' '+n,hardSay:'Zor '+G.t.tr.stop.toLowerCase()+'! Ödül 2 kat!',paxTotal:n=>n+' '+G.t.tr.unit,nextRank:(n,r)=>r+' için '+n+' '+G.t.tr.unit,maxRank:'En yüksek rütbe',hardT:'Zor '+G.t.tr.stop.toLowerCase()+'!',hardX:'Daha çok renk, daha çetin bölüm. Ödül iki kat jeton!',
  start:'Başla',streakOn:(n,l)=>'Seri x'+n+' bonusu: '+l,streakWarn:n=>'Şimdi çıkarsan x'+n+' serin sıfırlanır!',streak:n=>'Seri x'+n,shop:'Dükkan',shopSub:'Jetonlarını süslere harca. Oyunu zorlaştırmaz, sadece havalı durur.',use:'Kullan',using:'Kullanılıyor',evOnly:'Etkinlik ödülü',close:'Kapat',event:'Etkinlik',evLeft:t=>t+' kaldı',evProg:(n,m)=>'Etkinlik: '+n+'/'+m,evFinal:'Final ödülü',evDone:'Etkinlik bitti! Gelecek hafta yenisi geliyor.',evBack:'Etkinliğe dön',evPlay:n=>'Oyna · '+n+'/'+EV_N,evWonT:'Etkinlik tamamlandı!',evWonX:i=>'Özel ödül açıldı: '+i,rateT:'Oyunu beğendin mi?',rateX:'Yıldızlara dokun, puanını ver.',rateThx:'Teşekkürler! Google Play\'e çıkınca seni puan sayfasına götüreceğiz.',rateLow:'Neyi daha iyi yapalım? Kısaca yaz:',send:'Gönder',later:'Sonra',vib:on=>'Titreşim: '+(on?'Açık':'Kapalı'),mus:on=>'Müzik: '+(on?'Açık':'Kapalı'),d:'g',h:'s',m:'dk',boostOn:'Seçildi'},
 en:{playN:n=>'Play · '+G.t.en.stop+' '+n,left:(n,h)=>n+' '+G.t.en.stop.toLowerCase()+'s to '+h,chestReady:G.t.en.zone+' done! Open your chest.',pax:n=>'+'+n+' '+G.t.en.verb,rankUp:r=>'Rank up: '+r+'!',toMap:'Back to map',ok:'Got it',claim:'Claim',chestT:h=>h+' complete!',chestX:h=>'New '+G.t.en.zone.toLowerCase()+' unlocked: '+h,giftT:'Daily gift',giftX:d=>'Streak: day '+d+'. Come back daily for bigger gifts!',giftNo:'New gift tomorrow.',hard:'HARD',stopN:n=>G.t.en.stop+' '+n,hardSay:'Hard '+G.t.en.stop.toLowerCase()+'! Double reward!',paxTotal:n=>n+' '+G.t.en.unit,nextRank:(n,r)=>n+' more '+G.t.en.unit+' to '+r,maxRank:'Top rank',hardT:'Hard '+G.t.en.stop.toLowerCase()+'!',hardX:'More colours, tougher puzzle. Double coin reward!',
  start:'Start',streakOn:(n,l)=>'Streak x'+n+' bonus: '+l,streakWarn:n=>'Leave now and your x'+n+' streak resets!',streak:n=>'Streak x'+n,shop:'Shop',shopSub:'Spend coins on style. It never changes difficulty, it just looks cool.',use:'Use',using:'Equipped',evOnly:'Event reward',close:'Close',event:'Event',evLeft:t=>t+' left',evProg:(n,m)=>'Event: '+n+'/'+m,evFinal:'Final reward',evDone:'Event complete! A new one arrives next week.',evBack:'Back to event',evPlay:n=>'Play · '+n+'/'+EV_N,evWonT:'Event complete!',evWonX:i=>'Exclusive reward unlocked: '+i,rateT:'Enjoying the game?',rateX:'Tap the stars to rate it.',rateThx:'Thank you! Once we\'re on Google Play we\'ll take you to the rating page.',rateLow:'What should we improve? Tell us briefly:',send:'Send',later:'Later',vib:on=>'Vibration: '+(on?'On':'Off'),mus:on=>'Music: '+(on?'On':'Off'),d:'d',h:'h',m:'m',boostOn:'Selected'}
};
const ut=()=>UT[save.lang];
save.stars=save.stars||[];save.pax=save.pax||0;save.chests=save.chests||[];save.gift=save.gift||{d:'',s:0};save.seen=save.seen||[];
save.streak=save.streak||0;save.owned=save.owned||[G.shop[0].id];save.equip=save.equip||G.shop[0].id;save.ev=save.ev||{w:-1,n:0};save.vib=save.vib!==false;save.log=save.log||[];
let cur=0,helps=0,levelPax=0,prevLvl=save.lvl,evMode=false,boostOn=false,combo=0,comboT=0,pendingRate=false;
curTh=G.hoods[0].th;
const rankOf=p=>{let r=0;G.ranks.forEach((x,i)=>{if(p>=x[0])r=i});return r};
const rName=i=>G.ranks[i][save.lang==='tr'?1:2];
const hoodName=h=>G.hoods[Math.min(h,G.hoods.length-1)].tr;
const dkey=t=>{const d=new Date(t);return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()};
const giftReady=()=>save.gift.d!==dkey(Date.now());
const chestReady=h=>save.lvl>=(h+1)*PER_HOOD&&!save.chests.includes(h);
const itemName=id=>{const it=G.shop.find(x=>x.id===id);return it?it[save.lang]:''};

/* analytics: kept locally now, forwarded to Firebase once the app wrapper provides it */
function track(ev,p={}){save.log.push(Object.assign({ev,t:Date.now()},p));if(save.log.length>3000)save.log.splice(0,save.log.length-3000);store();try{if(window.AppAnalytics)window.AppAnalytics.logEvent(ev,JSON.stringify(p))}catch(e){}}
/* haptics */
const buzz=p=>{if(save.vib&&navigator.vibrate)try{navigator.vibrate(p)}catch(e){}};

/* injected UI */
stage.insertAdjacentHTML('beforeend','<div id="combo"></div><div id="toast"></div>'+
 '<div id="shop" class="ov hide"><div class="card wide"><h2 id="shopT"></h2><p id="shopX"></p><div id="shopGrid"></div><button class="btn ghost" id="shopClose"></button></div></div>'+
 '<div id="ev" class="ov hide"><div class="card wide"><div class="evHead"><h2 id="evT"></h2><span id="evTime"></span></div><p id="evX"></p><div id="evPath"></div><div id="evFinal"></div><button class="btn" id="evPlay"></button><button class="btn ghost" id="evClose"></button></div></div>');
$('map').insertAdjacentHTML('beforeend','<div id="mapSide"><button class="side" id="evBtn"><svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="3" fill="#2f7de1"/><rect x="3" y="5" width="18" height="5" rx="2" fill="#e8423b"/><path d="M12 11.5l1.5 3 3.3.4-2.4 2.3.6 3.3-3-1.6-3 1.6.6-3.3-2.4-2.3 3.3-.4z" fill="#ffd84a"/></svg><b id="evBtnT"></b><small id="evBtnTime"></small></button><button class="side" id="shopBtn"><svg viewBox="0 0 24 24"><path d="M5 8h14l-1.2 12.2a2 2 0 0 1-2 1.8H8.2a2 2 0 0 1-2-1.8z" fill="#2fb36b"/><path d="M9 9V7a3 3 0 0 1 6 0v2" stroke="#fff" stroke-width="2" fill="none"/></svg><b id="shopBtnT"></b></button></div><div id="streakB" class="hide"></div>');
const lo=$(G.overlays[2]);lo.querySelector('h2').insertAdjacentHTML('afterend','<div id="lNear"></div>');lo.querySelector('.btn').insertAdjacentHTML('beforebegin','<div id="lStreak"></div>');
$('bLang').parentNode.insertAdjacentHTML('beforeend','<button class="btn ghost" id="bVib"></button><button class="btn ghost" id="bMus"></button>');

function toast(t){const e=$('toast');e.textContent=t;e.classList.remove('go');void e.offsetWidth;e.classList.add('go')}
function comboHit(){
  const now=performance.now();combo=now-comboT<G.comboWin*1000?combo+1:1;comboT=now;
  if(combo<2)return;
  const L=G.combo[save.lang],txt=L[Math.min(combo-2,L.length-1)],e=$('combo');
  e.innerHTML=`<b>${txt}</b><i>x${combo}</i>`;e.classList.remove('go');void e.offsetWidth;e.classList.add('go');
  const bonus=combo*2;save.coins+=bonus;earned+=bonus;
  SFX.done(combo);JU.shake(3+Math.min(combo,5));JU.hit(.07);buzz(18);hud();
}

function hudLvl(){$('lvl').textContent=evMode?G.event[save.lang][0]+' '+(save.ev.n+1)+'/'+EV_N:(save.lang==='tr'?'Bölüm ':'Level ')+(cur+1)}
function progTexts(){const u=ut();$('mLvl').textContent=hoodName(Math.floor(Math.min(save.lvl,MAXLV-1)/PER_HOOD))+' · '+u.paxTotal(save.pax);$('bNext').textContent=G.t[save.lang].next;$('bMap').textContent=evMode?u.evBack:u.toMap;if($('bLoseMap'))$('bLoseMap').textContent=evMode?u.evBack:u.toMap;$('bVib').textContent=u.vib(save.vib);$('bMus').textContent=u.mus(save.music);$('shopBtnT').textContent=u.shop;$('evBtnT').textContent=u.event;$('shopT').textContent=u.shop;$('shopX').textContent=u.shopSub;$('shopClose').textContent=u.close;$('evClose').textContent=u.toMap}

/* ---------- map ---------- */
let nodePos=[];
const CHEST=(open)=>'<svg viewBox="0 0 64 56"><ellipse cx="32" cy="52" rx="26" ry="4" fill="#000" opacity=".35"/><rect x="7" y="24" width="50" height="26" rx="4" fill="#8a4f22"/><rect x="7" y="24" width="50" height="26" rx="4" fill="url(#cg)"/>'+(open?'<path d="M7 24 L12 4 Q32 -2 52 4 L57 24Z" fill="#a8652e"/><ellipse cx="32" cy="24" rx="20" ry="5" fill="#ffe27a"/>':'<path d="M7 26 Q7 8 32 8 Q57 8 57 26Z" fill="#a8652e"/>')+'<rect x="7" y="23" width="50" height="5" fill="#f5c518"/><rect x="28" y="21" width="8" height="12" rx="2" fill="#f5c518" stroke="#a88400"/><rect x="14" y="28" width="4" height="22" fill="#5a3214" opacity=".5"/><rect x="46" y="28" width="4" height="22" fill="#5a3214" opacity=".5"/><defs><linearGradient id="cg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#000" stop-opacity=".2"/></linearGradient></defs></svg>';
function buildMap(){
  const items=[];let y=110,n=0;
  for(let h=0;h<G.hoods.length;h++){
    const y0=y;items.push({k:'banner',h,y:y+40});y+=120;
    for(let j=0;j<PER_HOOD;j++){items.push({k:'node',i:h*PER_HOOD+j,y,x:200+Math.sin(n*1.05)*105});y+=98;n++}
    items.push({k:'chest',h,y,x:200+Math.sin(n*1.05)*105});y+=104;n++;
    items.unshift({k:'band',h,y0,y1:y});
  }
  items.push({k:'soon',y:y+30});const total=y+140,top=v=>total-v;nodePos=[];
  let html='';const pts=[];
  for(const it of items)if(it.k==='band'){const c=G.hoods[it.h].c;html+=`<div class="band" style="top:${top(it.y1)}px;height:${it.y1-it.y0}px;background:linear-gradient(180deg,${c}26,${c}0c 60%,${c}2a)"></div>`}
  html+=`<svg class="road" width="400" height="${total}"><path id="roadP" fill="none" stroke="${G.road[0]}" stroke-width="30" stroke-linecap="round"/><path id="roadP2" fill="none" stroke="${G.road[1]}" stroke-width="24" stroke-linecap="round"/><path id="roadP3" fill="none" stroke="${G.road[2]}" stroke-width="3" stroke-dasharray="12 12" stroke-linecap="round"/></svg>`;
  for(const it of items){
    if(it.k==='banner'){const H_=G.hoods[it.h],open=save.lvl>=it.h*PER_HOOD;html+=`<div class="banner${open?'':' locked'}" style="top:${top(it.y)}px;--c:${H_.c}"><b>${H_.tr}</b><small>${save.lang==='tr'?H_.sub:H_.en}</small></div>`}
    if(it.k==='node'){const i=it.i,done=i<save.lvl,isCur=i===save.lvl&&save.lvl<MAXLV,lock=i>save.lvl,hard=i%5===4,st=save.stars[i]||0;
      pts.push([it.x,top(it.y)]);nodePos[i]={x:it.x,y:top(it.y)};
      html+=`<button class="node${done?' done':''}${isCur?' cur':''}${lock?' lock':''}${hard&&!done&&!lock?' hard':''}" data-i="${i}" style="left:${it.x}px;top:${top(it.y)}px" aria-label="${ut().stopN(i+1)}">${lock?'<i class="lk"></i>':i+1}${hard?`<em>${ut().hard}</em>`:''}${done?`<span class="st">${'★'.repeat(st)}<s>${'★'.repeat(3-st)}</s></span>`:''}</button>`}
    if(it.k==='chest'){const rd=chestReady(it.h),op=save.chests.includes(it.h);pts.push([it.x,top(it.y)]);
      html+=`<button class="chest${rd?' ready':''}${op?' open':''}" data-h="${it.h}" style="left:${it.x}px;top:${top(it.y)}px" aria-label="chest">${CHEST(op)}</button>`}
    if(it.k==='soon')html+=`<div class="banner locked" style="top:${top(it.y)}px;--c:#444"><b>${G.t[save.lang].soon}</b></div>`;
  }
  pts.reverse();
  html+=`<div id="mapBus">${G.token}</div>`;
  const inner=$('mapInner');inner.style.height=total+'px';inner.innerHTML=html;inner.style.zoom=S;
  let d='M'+pts[0][0]+' '+pts[0][1];for(let i=1;i<pts.length;i++){const[a,b]=pts[i-1],[c,e]=pts[i];d+=` C${a} ${(b+e)/2} ${c} ${(b+e)/2} ${c} ${e}`}
  ['roadP','roadP2','roadP3'].forEach(id=>$(id).setAttribute('d',d));
  inner.querySelectorAll('.node').forEach(b=>b.onclick=()=>{unlock();const i=+b.dataset.i;if(i>save.lvl){b.classList.remove('nope');void b.offsetWidth;b.classList.add('nope');SFX.err();buzz(30);return}buzz(10);startLevel(i)});
  inner.querySelectorAll('.chest').forEach(b=>b.onclick=()=>{unlock();openChest(+b.dataset.h,b)});
}
function placeBus(i,anim){const p=nodePos[Math.min(i,MAXLV-1)];if(!p)return;const b=$('mapBus');if(!anim)b.style.transition='none';b.style.left=p.x+'px';b.style.top=p.y+'px';if(!anim){void b.offsetWidth;b.style.transition=''}}
const weekKey=()=>Math.floor((Date.now()/864e5+3)/7);
function evSync(){const w=weekKey();if(save.ev.w!==w){save.ev={w,n:0};store()}}
function evLeft(){const end=((weekKey()+1)*7-3)*864e5,ms=Math.max(0,end-Date.now()),u=ut(),d=Math.floor(ms/864e5),h=Math.floor(ms%864e5/36e5),m=Math.floor(ms%36e5/6e4);return d>0?d+u.d+' '+h+u.h:h>0?h+u.h+' '+m+u.m:m+u.m}
function mapHud(){
  evSync();
  $('mCoins').textContent=save.coins;const r=rankOf(save.pax),nx=G.ranks[r+1];
  $('rankName').textContent=rName(r);$('rankSub').textContent=nx?ut().nextRank(nx[0]-save.pax,rName(r+1)):ut().maxRank;
  $('rankBar').style.width=(nx?(save.pax-G.ranks[r][0])/(nx[0]-G.ranks[r][0])*100:100)+'%';
  $('gift').classList.toggle('ready',giftReady());
  $('evBtn').classList.toggle('ready',save.ev.n<EV_N);$('evBtnTime').textContent=save.ev.n<EV_N?evLeft():'✓';
  $('streakB').classList.toggle('hide',save.streak<2);$('streakB').innerHTML=`<i></i>${ut().streak(save.streak)}`;
  const ch=G.hoods.findIndex((_,h)=>chestReady(h));
  $('mPlay').textContent=ch>=0?ut().chestReady:save.lvl>=MAXLV?G.t[save.lang].allDone:ut().playN(save.lvl+1);
}
function openMap(){
  evMode=false;state='map';G.overlays.concat(['hud','tip','ev','shop']).forEach(i=>show(i,false));show('map',true);buildMap();mapHud();progTexts();musPlay('map');
  const target=Math.min(save.lvl,MAXLV-1),from=Math.min(prevLvl,MAXLV-1);
  placeBus(from,false);
  const sc=$('mapScroll'),p=nodePos[target];sc.scrollTop=p.y*S-sc.clientHeight*.55;
  if(from!==target)setTimeout(()=>{placeBus(target,true);G.mapSound();buzz(20)},450);
  prevLvl=save.lvl;
}
function popup(title,text,reward,btn,cb,art){
  $('popTitle').textContent=title;$('popText').textContent=text;$('popReward').innerHTML=reward||'';$('popReward').classList.toggle('hide',!reward);$('popBtn').textContent=btn;$('popArt').innerHTML=art||'';
  show('pop',true);$('popBtn').onclick=()=>{show('pop',false);cb&&cb()};
}
const coinLine=n=>`<span style="display:flex;align-items:center;gap:6px"><span class="coin big"></span>+${n}</span>`;
function openChest(h,el){
  if(!chestReady(h)){if(el){el.classList.remove('nope');void el.offsetWidth;el.classList.add('nope')}buzz(30);return}
  const amt=150+h*50;save.chests.push(h);save.coins+=amt;store();track('chest_open',{h});buzz([30,40,60]);
  [523,659,784,1047,1319].forEach((f,i)=>snd(f,.2,'triangle',.11,0,i*.1));
  popup(ut().chestT(hoodName(h)),h+1<G.hoods.length?ut().chestX(hoodName(h+1)):G.t[save.lang].allDone,coinLine(amt),ut().claim,()=>{buildMap();mapHud();placeBus(Math.min(save.lvl,MAXLV-1),false)},'<div class="popChest">'+CHEST(true)+'</div>');
}
function claimGift(){
  if(!giftReady()){popup(ut().giftT,ut().giftNo,'',ut().ok);return}
  save.gift.s=save.gift.d===dkey(Date.now()-864e5)?Math.min(7,save.gift.s+1):1;save.gift.d=dkey(Date.now());const amt=30*save.gift.s;save.coins+=amt;store();track('gift_claim',{day:save.gift.s});buzz([20,30,20]);
  [659,880,1175].forEach((f,i)=>snd(f,.16,'triangle',.1,0,i*.1));
  const days=Array.from({length:7},(_,i)=>`<i class="${i<save.gift.s?'on':''}">${i+1}</i>`).join('');
  popup(ut().giftT,ut().giftX(save.gift.s),coinLine(amt)+`<div class="days">${days}</div>`,ut().claim,mapHud,'<div class="popChest">'+CHEST(true)+'</div>');
}

/* ---------- shop ---------- */
function openShop(){
  const g=$('shopGrid');
  g.innerHTML=G.shop.map(it=>{const own=save.owned.includes(it.id),eq=save.equip===it.id;
    const b=eq?`<span class="tag on">${ut().using}</span>`:own?`<button class="sb" data-a="use" data-id="${it.id}">${ut().use}</button>`:it.ev?`<span class="tag">${ut().evOnly}</span>`:`<button class="sb buy" data-a="buy" data-id="${it.id}"${save.coins<it.price?' disabled':''}><span class="coin"></span>${it.price}</button>`;
    return `<div class="item${eq?' eq':''}">${it.svg}<b>${it[save.lang]}</b>${b}</div>`}).join('');
  g.querySelectorAll('[data-a]').forEach(b=>b.onclick=()=>{const it=G.shop.find(x=>x.id===b.dataset.id);
    if(b.dataset.a==='buy'){if(save.coins<it.price)return;save.coins-=it.price;save.owned.push(it.id);track('shop_buy',{id:it.id,price:it.price});[784,988,1319].forEach((f,i)=>snd(f,.14,'triangle',.1,0,i*.08));buzz([20,30,40])}
    else{snd(620,.08,'triangle',.08);buzz(12)}
    save.equip=it.id;store();SC={};openShop();mapHud()});
  show('shop',true);
}
/* ---------- weekly event ---------- */
const evLevelIdx=n=>Math.min(MAXLV-1,25+n*18);
function openEvent(){
  evSync();evMode=false;const E=G.event[save.lang],u=ut();
  $('evT').textContent=E[0];$('evX').textContent=E[1];$('evTime').textContent=u.evLeft(evLeft());
  $('evPath').innerHTML=Array.from({length:EV_N},(_,i)=>`<i class="${i<save.ev.n?'done':i===save.ev.n?'cur':''}">${i<save.ev.n?'✓':i+1}</i>`).join('<s></s>')+`<s></s><span class="evChest${save.ev.n>=EV_N?' open':''}">${CHEST(save.ev.n>=EV_N)}</span>`;
  const evItem=G.shop.find(x=>x.ev);
  $('evFinal').innerHTML=`<small>${u.evFinal}</small><span class="coin"></span> 500 + ${evItem?evItem.svg+evItem[save.lang]:''}`;
  const done=save.ev.n>=EV_N;$('evPlay').textContent=done?u.evDone:u.evPlay(save.ev.n+1);$('evPlay').disabled=done;
  state='map';G.overlays.concat(['hud','tip']).forEach(i=>show(i,false));show('map',true);show('ev',true);
}
function startEvent(){if(save.ev.n>=EV_N)return;show('ev',false);evMode=true;cur=evLevelIdx(save.ev.n);preLevel(go)}

/* ---------- level flow ---------- */
function go(){
  curTh=evMode?G.evTh:G.hoods[Math.floor(cur/PER_HOOD)].th;WX=[];
  gameGen(cur);helps=0;levelPax=0;combo=0;state='play';G.overlays.concat(['map','pop','ev','shop']).forEach(x=>show(x,false));show('hud',true);
  const notes=[];
  if(boostOn){G.boost.apply();notes.push(G.boost[save.lang][0])}
  if(save.streak>=2){G.streakBonus();notes.push(ut().streakOn(save.streak,G.streakLbl[save.lang]))}
  boostOn=false;texts();
  musPlay(curTh.mus);
  track('level_start',{lvl:cur,ev:evMode,streak:save.streak});
  if(cur===0&&!evMode){$('tip').textContent=tx().tip;show('tip',true);$('tip').style.opacity=1}
  else if(!evMode&&cur%5===4)setTimeout(()=>say(ut().hardSay,200,G.sayY,true),500);
  if(notes.length)setTimeout(()=>toast(notes.join(' · ')),350);
}
function preLevel(cb){
  if(!evMode&&cur<2){cb();return}
  const u=ut(),B=G.boost[save.lang],can=save.coins>=G.boost.price;boostOn=false;
  const html=`<button class="boostT" id="boostT"${can?'':' disabled'}>${G.boost.icon}<span><b>${B[0]}</b><small>${B[1]}</small></span><em><span class="coin"></span>${G.boost.price}</em></button>`+(save.streak>=2?`<div class="streakLine"><i></i>${u.streakOn(save.streak,G.streakLbl[save.lang])}</div>`:'');
  const title=evMode?G.event[save.lang][0]+' · '+(save.ev.n+1)+'/'+EV_N:hoodName(Math.floor(cur/PER_HOOD))+' · '+u.stopN(cur+1);
  popup(title,G.goal[save.lang],html,u.start,()=>{if(boostOn){if(save.coins<G.boost.price){boostOn=false}else{save.coins-=G.boost.price;store();track('booster_buy',{lvl:cur})}}cb()});
  $('boostT').onclick=()=>{boostOn=!boostOn;$('boostT').classList.toggle('on',boostOn);snd(boostOn?760:420,.08,'triangle',.08);buzz(10)};
}
function startLevel(i){
  evMode=false;cur=Math.min(i,MAXLV-1);
  const f=cur===4?{tr:[UT.tr.hardT,UT.tr.hardX],en:[UT.en.hardT,UT.en.hardX]}:G.feat[cur];
  if(f&&!save.seen.includes(cur)){save.seen.push(cur);store();show('map',false);const L=f[save.lang];popup(L[0],L[1],'',ut().ok,()=>preLevel(go),f.art||'');if(typeof showDemo==='function')showDemo(cur)}else preLevel(go);
}
function onLose(left){
  track('level_lose',{lvl:cur,ev:evMode,left});buzz([70,50,90]);
  $('lNear').textContent=left>0&&left<=G.nearMax?G.near[save.lang](left):'';
  $('lStreak').textContent=save.streak>=2?ut().streakWarn(save.streak):'';
}
function loseExit(){if(save.streak){track('streak_lost',{n:save.streak});save.streak=0;store()}}
function winLevel(st){
  state='win';buzz([25,40,25,40,60]);
  const r0=rankOf(save.pax);save.pax+=levelPax;const r1=rankOf(save.pax);save.streak=Math.min(99,save.streak+1);
  const h=Math.floor(cur/PER_HOOD);
  if(evMode){
    save.ev.n++;const fin=save.ev.n>=EV_N,bonus=60+st*10+(fin?500:0);save.coins+=bonus;earned+=bonus;
    if(fin){const it=G.shop.find(x=>x.ev);if(it&&!save.owned.includes(it.id))save.owned.push(it.id)}
    track('event_win',{n:save.ev.n,st});
    $('wSub').textContent=ut().evProg(save.ev.n,EV_N);$('wHood').textContent=fin?ut().evWonX(itemName((G.shop.find(x=>x.ev)||{}).id)):'';
    $('bNext').classList.add('hide');
  }else{
    const hard=cur%5===4,first=cur>=save.lvl,bonus=(hard?100:50)+st*10;
    save.coins+=bonus;earned+=bonus;save.stars[cur]=Math.max(save.stars[cur]||0,st);
    if(first)save.lvl=Math.min(MAXLV,cur+1);
    track('level_win',{lvl:cur,st,first});
    $('wSub').textContent=ut().pax(levelPax);
    const left=(h+1)*PER_HOOD-save.lvl;
    $('wHood').textContent=chestReady(h)?ut().chestReady:left>0&&h+1<G.hoods.length?ut().left(left,hoodName(h+1)):'';
    $('bNext').classList.toggle('hide',chestReady(h)||cur+1>=MAXLV);
    if(st===3&&cur>=5&&!save.rated&&cur>=(save.rateAt||0))pendingRate=true;
  }
  store();texts();
  $('wCoins').textContent=earned;
  $('wStars').innerHTML=[0,1,2].map(i=>`<b class="${i<st?'on':''}" style="animation-delay:${.25+i*.28}s">★</b>`).join('');
  [0,1,2].forEach(i=>{if(i<st)setTimeout(()=>{SFX.star(i);buzz(15)},650+i*280)});
  const nx=G.ranks[r1+1];$('wRank').innerHTML=`<span>${rName(r1)}${save.streak>=2?` · <u>${ut().streak(save.streak)}</u>`:''}</span><div class="bar"><i style="width:${nx?(save.pax-G.ranks[r1][0])/(nx[0]-G.ranks[r1][0])*100:100}%"></i></div>`+(r1>r0?`<em>${ut().rankUp(rName(r1))}</em>`:'');
  SFX.win();setTimeout(()=>show('win',true),350);
  hud();
}
function ratePrompt(cb){
  pendingRate=false;const u=ut();
  popup(u.rateT,u.rateX,`<div class="rate">${[1,2,3,4,5].map(n=>`<button data-r="${n}" aria-label="${n}">★</button>`).join('')}</div><div id="rateMore"></div>`,u.later,()=>{save.rateAt=cur+6;store();cb()});
  document.querySelectorAll('.rate button').forEach(b=>b.onclick=()=>{const r=+b.dataset.r;document.querySelectorAll('.rate button').forEach(x=>x.classList.toggle('on',+x.dataset.r<=r));save.rated=true;track('rate',{r});buzz(12);
    $('popBtn').textContent=u.ok;$('popBtn').onclick=()=>{show('pop',false);cb()};
    if(r>=4)$('rateMore').innerHTML=`<p>${u.rateThx}</p>`;
    else{$('rateMore').innerHTML=`<p>${u.rateLow}</p><textarea id="fb" rows="3" maxlength="300"></textarea><button class="btn ghost" id="fbSend">${u.send}</button>`;$('fbSend').onclick=()=>{track('feedback',{r,text:$('fb').value.slice(0,300)});show('pop',false);cb()}}
    store()});
}

/* ---------- bindings ---------- */
$('bPlay').onclick=()=>{unlock();if(save.lvl===0&&!save.stars.length)startLevel(0);else openMap()};
$('bLang').onclick=()=>{save.lang=save.lang==='tr'?'en':'tr';store();SC={};texts()};
$('bVib').onclick=()=>{save.vib=!save.vib;store();texts();buzz(30)};
$('menu').addEventListener('pointerdown',()=>{unlock();musPlay('map')});
$('bNext').onclick=()=>{const g=()=>startLevel(cur+1);pendingRate?ratePrompt(g):g()};
$('bMap').onclick=()=>{const g=()=>evMode?openEvent():openMap();pendingRate?ratePrompt(g):g()};
if($('bLoseMap')){$('bLoseMap').onclick=()=>{loseExit();evMode?openEvent():openMap()}}
function retry(){loseExit();if(evMode){cur=evLevelIdx(save.ev.n);preLevel(go)}else startLevel(cur)}
$('bRetry').onclick=()=>{unlock();retry()};
$('home').onclick=()=>evMode?openEvent():openMap();
$('mBack').onclick=()=>{state='menu';show('map',false);texts();show('menu',true);musPlay('map')};
$('bMus').onclick=()=>{unlock();save.music=!save.music;store();texts();if(save.music)musPlay(state==='play'?curTh.mus:'map');musVol()};
$('mute').onclick=()=>{unlock();save.mute=!save.mute;store();hud();musVol()};
$('mPlay').onclick=()=>{unlock();buzz(10);const h=G.hoods.findIndex((_,h)=>chestReady(h));if(h>=0){openChest(h);return}if(save.lvl<MAXLV)startLevel(save.lvl)};
$('gift').onclick=()=>{unlock();claimGift()};
$('shopBtn').onclick=()=>{unlock();buzz(10);openShop()};$('shopClose').onclick=()=>{show('shop',false);buildMap();mapHud();placeBus(Math.min(save.lvl,MAXLV-1),false)};
$('evBtn').onclick=()=>{unlock();buzz(10);openEvent()};$('evClose').onclick=()=>{show('ev',false);openMap()};$('evPlay').onclick=()=>{unlock();startEvent()};
addEventListener('resize',()=>{if(state==='map')$('mapInner').style.zoom=S});
setTimeout(()=>{$('logo').style.opacity=0;setTimeout(()=>{show('logo',false);state='menu';texts();show('menu',true)},400)},1700);
