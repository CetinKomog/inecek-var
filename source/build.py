import frgen
import re,sys
sys.path.insert(0,'/home/claude');import extras
prog=open('/home/claude/music.js').read()+'\n'+open('/home/claude/prog.js').read()+'\n'+open('/home/claude/aud.js').read()+'\n'+open('/home/claude/juice.js').read()+'\n'+open('/home/claude/ads.js').read()+'\n'+frgen.frjs()
import audg,frgen
COMMON=[("const W=400,H=760;","const W=400;let H=760;"),
 ("function fit(){S=Math.min(innerWidth/W,innerHeight/H);","function fit(){H=Math.max(760,Math.min(900,Math.round(innerHeight*W/Math.max(1,innerWidth))));S=Math.min(innerWidth/W,innerHeight/H);"),
("function loop(now){const dt=Math.min(.05,(now-last)/1000);last=now;","function loop(now){let dt=Math.min(.05,(now-last)/1000);last=now;juTick(dt);perfTick(now);if(JU.stop>0){JU.stop-=dt;dt*=.12}"),
 ("DPR=Math.min(devicePixelRatio||1,","DPR=Math.min(devicePixelRatio||1,window.DPRCAP||(window.DPRCAP=+localStorage.getItem('dprcap')||((navigator.deviceMemory||8)<=2||(navigator.hardwareConcurrency||8)<=4?2:9)),")]
AUDG={'inecek-var':audg.INECEK,'cay-ocagi':audg.CAY,'simitci':audg.SIMIT}
css=open('/home/claude/shared.css').read()
css=css.replace('#0e131bf2','color-mix(in srgb,var(--m2) 95%,transparent)').replace('#0e131b00','transparent')
css=css.replace('background:linear-gradient(#2a3342,#171c25)','background:linear-gradient(var(--c1),var(--c2))')
css=css.replace('background:linear-gradient(#232a36ee,#10141bee)','background:linear-gradient(var(--c1),var(--c2))')
shared_html=open('/home/claude/shared.html').read()
WIN='''<div id="win" class="ov hide">
  <div class="stars" id="wStars"></div>
  <h2 id="wTitle"></h2>
  <p id="wSub"></p>
  <div class="pill" style="font-size:22px;height:46px"><span class="coin"></span>+<span id="wCoins">0</span></div>
  <div id="wRank"></div>
  <div id="wHood"></div>
  <button class="btn" id="bNext"></button>
  <button class="btn ghost" id="bMap"></button>
</div>'''

def build(src,out,theme,glue,patches):
    patches=list(patches)+COMMON+audg.SFXP[out.split('/')[-2]]
    glue=glue.replace('function gameGen(i){gen(i)}',AUDG[out.split('/')[-2]]+'\nfunction gameGen(i){gen(i)}',1)
    s=open(src).read()
    for a,b in patches:
        assert a in s,('patch missing',a[:60])
        s=s.replace(a,b,1)
    s=re.sub(r'<div id="win" class="ov hide">.*?</div>\n+(?=<div id="(lose|stuck)")',WIN+'\n',s,flags=re.S)
    s=s.replace('  <button class="btn ghost" id="bRetry"></button>\n</div>','  <button class="btn ghost" id="bRetry"></button>\n  <button class="btn ghost" id="bLoseMap"></button>\n</div>',1)
    s=s.replace('</div></div>\n\n<script>',shared_html+'</div></div>\n\n<script>',1)
    s=s.replace('</style>',':root{'+theme+'}\n'+css+'\n#pop{z-index:20}\n'+audg.CSS+'\n</style>',1)
    a=s.index('const show=(id,on)=>');b=s.index('texts();gen(save.lvl);requestAnimationFrame(loop);')
    s=s[:a]+glue+'\n'+prog+'\ntexts();gen(0);requestAnimationFrame(loop);'+s[b+len('texts();gen(save.lvl);requestAnimationFrame(loop);'):]
    s=s.replace("if(state!=='logo'&&state!=='menu')update(dt);else clock+=dt;draw();","if(state==='map'){requestAnimationFrame(loop);return}if(state!=='logo'&&state!=='menu')update(dt);else clock+=dt;draw();",1)
    s=s.replace('</div></div>\n\n<script>','</div></div>\n\n<script>')
    s,left=frgen.post(s)
    if left:print('UNHANDLED',out,left[:5])
    open(out,'w').write(s)
    js=re.findall(r'<script>(.*?)</script>',s,re.S)[-1]
    open('/tmp/g.js','w').write(js)
    t=s.replace('texts();gen(0);requestAnimationFrame(loop);','texts();gen(0);requestAnimationFrame(loop);\nwindow.__t={win:()=>{levelPax=40;finish(true)},openMap,combo:()=>{comboHit();comboHit();comboHit()},lose:()=>finish(false),lvl:i=>{cur=i;evMode=false;go();show("tip",false)},ev:()=>{evMode=true;cur=10;go()},mus:()=>[musKey,musStep,AC&&AC.state,MG&&MG.gain.value],x:s=>eval(s)};')
    t=t.replace('window.__t={',open('/home/claude/sims.js').read()+'\nwindow.__t={',1)
    open('/tmp/test_'+out.split('/')[-2]+'.html','w').write(t)

# ---------------- İnecek Var ----------------
BUS='<svg viewBox="0 0 300 160"><ellipse cx="150" cy="146" rx="120" ry="9" fill="#000" opacity=".4"/><path d="M30 40 Q30 26 46 26 H232 Q250 26 262 44 L282 84 Q286 92 286 100 V122 Q286 130 278 130 H30 Q22 130 22 122 V48 Q22 40 30 40Z" fill="#f5c518"/><rect x="22" y="96" width="264" height="8" fill="#1c4f97"/><g fill="#24384f"><rect x="36" y="40" width="40" height="34" rx="6"/><rect x="84" y="40" width="40" height="34" rx="6"/><rect x="132" y="40" width="40" height="34" rx="6"/></g><path d="M220 40 H240 Q248 40 254 50 L272 82 Q274 88 268 88 H220Z" fill="#24384f"/><circle cx="74" cy="130" r="20" fill="#1a1d23"/><circle cx="74" cy="130" r="9" fill="#9aa3ad"/><circle cx="234" cy="130" r="20" fill="#1a1d23"/><circle cx="234" cy="130" r="9" fill="#9aa3ad"/></svg>'
inecek_glue=r'''
const G={
 hoods:[
 {tr:'İstanbul',sub:'Kadıköy\'de ilk seferler',en:'First runs in Kadıköy',c:'#e8423b',th:{id:'ist',sk:'istanbul',mus:'istanbul',lot:{k:'cobble',c:['#7a7f87','#6a6f77']},prop:'lamp',amb:'gull',sky:['#5ea4dc','#f4d6a8'],sil:'#3e5276',as:['#252a33','#2e343e'],sw:['#e3d6bb','#cbbb9b'],sign:['#2f7de1','#1a4c94']}},
 {tr:'Ankara',sub:'Kızılay\'da karlı mesai',en:'Snowy rush hour in Kızılay',c:'#5b7ba6',th:{id:'ank',sk:'ankara',mus:'ankara',lot:{k:'snow',c:['#5a606a','#4e545e']},prop:'snowtree',sky:['#9fb2c6','#e4e9ef'],sil:'#5b6a7c',acc:'#cfd8e2',as:['#2a2f37','#353b45'],sw:['#dfe3e8','#bcc3cb'],sign:['#e8423b','#9e211c'],wx:'snow',tint:'rgba(210,225,255,.07)',deco:'snow'}},
 {tr:'İzmir',sub:'Konak\'ta gün batımı',en:'Sunset at Konak',c:'#ff8a2a',th:{id:'izm',sk:'izmir',mus:'izmir',lot:{k:'paver',c:['#b8705a','#a8614a']},prop:'palm',amb:'cloud',sky:['#e86a5a','#ffc27a'],sil:'#5a3446',as:['#2b2830','#38323a'],sw:['#d98a6a','#b86a4a'],sign:['#ff8a2a','#c2580a'],tint:'rgba(255,130,60,.09)'}},
 {tr:'Antalya',sub:'Konyaaltı sahil hattı',en:'Konyaaltı beach line',c:'#1fb5b0',th:{id:'ant',sk:'antalya',mus:'antalya',lot:{k:'paver',c:['#d8c49a','#cbb58a']},prop:'palm',amb:'cloud',sky:['#3fb0ea','#c9f0ff'],sil:'#4a7a9a',as:['#2c3038','#393e47'],sw:['#f0deb0','#d8c08a'],sign:['#1fb5b0','#127a77'],wx:'dust',tint:'rgba(255,230,140,.06)'}},
 {tr:'Trabzon',sub:'Meydan\'da yağmur var',en:'Rain over the Meydan',c:'#2fb36b',th:{id:'trb',sk:'trabzon',mus:'trabzon',lot:{k:'wet',c:['#2c333c','#252b33']},prop:'tea',sky:['#7d8f9b','#b7c5cc'],sil:'#355e42',acc:'#e9e2d2',as:['#1d2127','#262b32'],sw:['#a3ada3','#838e83'],sign:['#2fb36b','#1d7444'],wx:'rain',tint:'rgba(30,60,80,.14)',deco:'puddle'}},
 {tr:'Kapadokya',sub:'Göreme\'de gece seferi',en:'Night run in Göreme',c:'#9a5ae0',th:{id:'kap',sk:'kapadokya',mus:'kapadokya',lot:{k:'paver',c:['#b49878','#a68a6a']},prop:'rock',amb:'balloon',sky:['#2a2050','#d9806a'],sil:'#6a4636',acc:1,as:['#27232d','#332e38'],sw:['#e2c9a6','#c9a982'],sign:['#9a5ae0','#5f2f99'],wx:'lantern',tint:'rgba(70,30,110,.16)'}}],
 evTh:{id:'ev',sk:'istanbul',mus:'event',lot:{k:'cobble',c:['#8a8070','#7a7060']},prop:'lamp',amb:'gull',bunting:1,sky:['#ffb04a','#ffe7a8'],sil:'#7a3a2a',as:['#262a33','#30353f'],sw:['#efe0c0','#d4c19c'],sign:['#e8423b','#9e211c'],wx:'petal',tint:'rgba(255,180,80,.05)'},
 ranks:[[0,'Çırak','Apprentice'],[100,'Muavin','Conductor'],[300,'Şoför','Driver'],[700,'Kaptan','Captain'],[1500,'Usta','Master'],[3000,'Efsane','Legend']],
 t:{tr:{stop:'Durak',zone:'Şehir',unit:'yolcu',verb:'yolcu taşıdın',soon:'Yeni şehirler · Yakında',allDone:'Bütün şehirler bitti! Yenileri yakında.',next:'Sonraki durak'},en:{stop:'Stop',zone:'City',unit:'passengers',verb:'passengers carried',soon:'New cities · Soon',allDone:'Every city done! More coming soon.',next:'Next stop'}},
 feat:{5:{tr:['Yeni: Midibüs ve bavullu yolcular!','Bavullu yolcular sadece tavanında bagaj rafı olan büyük midibüse biner. Bavulsuzlar küçük dolmuşa. Renk de tutmalı!'],en:['New: Midibus & luggage!','Passengers with suitcases only ride the big midibus with a roof rack. Others take the small dolmuş. Colours must match too!'],art:'<div class="popBus">BUSSVG</div>'},10:{tr:['Yeni: Teyzeler!','Başörtülü teyzeler yavaş biner. Kuyruk yavaşlar, sabırlı ol.'],en:['New: Aunties!','Aunties board slowly. The queue slows down, be patient.']},13:{tr:['Yeni: Belediye otobüsü ve öğrenciler!','Okul çantalı, şapkalı öğrenciler sadece 8 kişilik, kırmızı tabelalı belediye otobüsüne biner. Bavullular midibüse, diğerleri dolmuşa.'],en:['New: City bus & students!','Students with school bags and caps only ride the 8-seat city bus with the red sign. Luggage goes to the midibus, everyone else takes the dolmuş.']},12:{tr:['Yeni hat: Turuncu!','Altıncı renk açıldı. Artık her renk sayılı.'],en:['New line: Orange!','A sixth colour opens up. Every colour counts now.']}},
 token:'BUSSVG',road:['#2b3039','#3a414c','#f5c518'],overlays:['menu','win','lose'],sayY:330,
 mapSound:()=>{snd(392,.14,'square',.04);snd(330,.2,'square',.04,0,.15)}
};
INECEK_EXTRA
function gameGen(i){gen(i)}
function hud(){hudLvl();$('coins').textContent=save.coins;$('mute').style.opacity=save.mute?.4:1;$('boost').disabled=save.coins<100||bays.length>=6;$('boost').style.opacity=$('boost').disabled?.45:1}
function texts(){const t=tx();document.documentElement.lang=save.lang;$('mSub').textContent=t.sub;$('bPlay').textContent=t.play;$('bLang').textContent=t.lang;$('wTitle').textContent=t.win;$('lTitle').textContent=t.lose;$('lSub').textContent=t.loseSub;$('bExtra').textContent=t.extra;$('bAd').textContent=t.ad;$('bRetry').textContent=t.retry;$('boost').textContent=save.lang==='tr'?'+Peron':'+Bay';progTexts();hud()}
function finish(won){
  if(won){winLevel(helps===0?3:helps===1?2:1);return}
  state='lose';onLose(queue.length);snd(220,.5,'sawtooth',.07,.5);$('bExtra').disabled=save.coins<100||bays.length>=6;$('bAd').disabled=adUsed||bays.length>=6;texts();setTimeout(()=>show('lose',true),300);store();hud();
}
function addBay(){if(bays.length>=6)return;bays.push(null);bays.forEach((b,i)=>{if(b)b.bay=i});stuckT=0;helps++}
cv.addEventListener('pointerdown',e=>{
  unlock();if(state!=='play')return;
  const r=cv.getBoundingClientRect(),x=(e.clientX-r.left)/S,y=(e.clientY-r.top)/S;
  if($('tip').style.opacity!=='0'){$('tip').style.opacity=0;setTimeout(()=>show('tip',false),400)}
  if(y>62&&y<430){tapLane(Math.max(0,Math.min(lanes.length-1,Math.floor((x-26)/(348/lanes.length)))))}
});
$('bRetry').onclick=()=>startLevel(cur);
$('bExtra').onclick=()=>{if(save.coins<100)return;save.coins-=100;store();addBay();state='play';show('lose',false);hud()};
$('bAd').onclick=()=>{adUsed=true;addBay();state='play';show('lose',false);hud()};
$('boost').onclick=()=>{if(save.coins<100||bays.length>=6||state!=='play')return;unlock();save.coins-=100;store();addBay();snd(700,.1,'triangle',.1,1.5);hud()};
$('mute').onclick=()=>{save.mute=!save.mute;store();hud()};
'''.replace('BUSSVG',BUS.replace("'","\\'")).replace('INECEK_EXTRA',extras.inecek_extra)
s0=open('/home/claude/inecek-var/v2.html').read()
gen_old=s0[s0.index("function gen(idx){"):s0.index("  const pool=[];for(let i=0;i<nl*per;i++)")]
inecek_p=[
 (gen_old,"""function lvCfg(i){const hard=i%5===4;return{k:Math.min(6,3+Math.floor(i/6)+(hard&&i>4?1:0)),lanes:Math.min(5,3+Math.floor(i/5)),per:Math.min(5,3+Math.floor(i/9)+(hard&&i>4&&i<25?1:0)),big:i>=5,teyze:i>=10}}
function gen(idx){
  const L=lvCfg(idx);
  const k=L.k,nl=L.lanes,per=L.per;
"""),
 ("const big=idx>=2&&Math.random()<.3;","const big=L.big&&Math.random()<.3;"),
 ("queue=queue.map(c=>({col:c,type:TYPES[Math.floor(Math.random()*TYPES.length)]","const TY=L.teyze?TYPES:TYPES.filter(t=>t!=='teyze');queue=queue.map(c=>({col:c,type:TY[Math.floor(Math.random()*TY.length)]"),
 ("const LV=[{k:3,lanes:3,per:3},{k:3,lanes:4,per:3},{k:4,lanes:4,per:4},{k:5,lanes:5,per:4},{k:6,lanes:5,per:4}];\n",""),
 ("f.b.filled++;flyers.splice","f.b.filled++;levelPax++;flyers.splice"),
 ("if(free<0){shakeLane=l;shakeT=.35;","if(free<0){buzz(30);shakeLane=l;shakeT=.35;"),
 ("const b=lane.shift();b.state='toBay';b.bay=free;bays[free]=b;","const b=lane.shift();buzz(8);b.state='toBay';b.bay=free;bays[free]=b;"),
 ("b.state='leave';bays[b.bay]=null;leaving.push(b);horn();","b.state='leave';bays[b.bay]=null;leaving.push(b);horn();comboHit();buzz(20);"),
 ("function busSpr(ci,cap){return spr('bus'+ci+'_'+cap+save.lang","function busSpr(ci,cap){return spr('bus'+ci+'_'+cap+save.lang+save.equip"),
 ("g.fillStyle='rgba(255,255,255,.16)';rrg(g,cx-21,t+4,7,bh-12,4);g.fill();","g.fillStyle='rgba(255,255,255,.16)';rrg(g,cx-21,t+4,7,bh-12,4);g.fill();"+extras.inecek_acc),
 ("for(let i=0;i<b.cap;i++)ch.push(b.col);","for(let i=0;i<b.cap;i++)ch.push({c:b.col,big:b.cap>4});"),
 ("const TY=L.teyze?TYPES:TYPES.filter(t=>t!=='teyze');queue=queue.map(c=>({col:c,type:TY[Math.floor(Math.random()*TY.length)],skin:Math.floor(Math.random()*4)}));","const TY=L.teyze?TYPES:TYPES.filter(t=>t!=='teyze');queue=queue.map(c=>({col:c.c,big:c.big,type:c.big?'bavul':TY[Math.floor(Math.random()*TY.length)],skin:Math.floor(Math.random()*4)}));"),
 ("const b=bays.find(b=>b&&b.state==='bay'&&b.col===f.col&&b.load<b.cap);","const b=bays.find(b=>b&&b.state==='bay'&&b.col===f.col&&(b.cap>4)===!!f.big&&b.load<b.cap);"),
 ("b.load<b.cap&&b.col!==front.col);","b.load<b.cap&&!(b.col===front.col&&(b.cap>4)===!!front.big));"),
 ("g.arc(cx,hy+2.6,1.6,.2,Math.PI-.2);g.stroke();","g.arc(cx,hy+2.6,1.6,.2,Math.PI-.2);g.stroke();if(p.type==='bavul'){const sx=cx+5.5,sy=by-5;const sg=g.createLinearGradient(sx,0,sx+10,0);sg.addColorStop(0,c.d);sg.addColorStop(.5,mix(c.c,'w',.25));sg.addColorStop(1,c.d);g.strokeStyle='#2a2a2a';g.lineWidth=1.5;g.beginPath();g.moveTo(sx+3,sy);g.lineTo(sx+3,sy-3.5);g.lineTo(sx+7,sy-3.5);g.lineTo(sx+7,sy);g.stroke();rrg(g,sx,sy,10.5,14,2.5);g.fillStyle=sg;g.fill();g.strokeStyle='rgba(0,0,0,.5)';g.lineWidth=1;g.stroke();g.fillStyle='#f0e2b0';g.fillRect(sx,sy+4,10.5,1.8);g.fillRect(sx,sy+9,10.5,1.8);g.fillStyle='#1a1a1a';g.beginPath();g.arc(sx+2.5,sy+14.5,1.3,0,7);g.arc(sx+8,sy+14.5,1.3,0,7);g.fill()}"),
 ("const c=COL[ci],bh=busH(cap),cx=34,cy=56,t=cy-bh/2,b=cy+bh/2;","const c=COL[ci],bh=busH(cap),cx=34,cy=56,t=cy-bh/2,b=cy+bh/2;if(cap>4){g.translate(cx,0);g.scale(1.14,1);g.translate(-cx,0)}"),
 ("rrg(g,48-24,70-bh/2,48,bh,13)","rrg(g,48-24*(cap>4?1.14:1),70-bh/2,48*(cap>4?1.14:1),bh,13)"),
 ("const x=b.x+(i%2?7:-7)","const x=b.x+(i%2?7:-7)*(b.cap>4?1.14:1)"),
 ("function bgSpr(){return spr('bg'+lanes.length+'_'+bays.length+save.lang","function bgSpr(){return spr('bg'+lanes.length+'_'+bays.length+save.lang+curTh.id"),
 ("gr.addColorStop(0,'#252a33');gr.addColorStop(1,'#2e343e');g.fillStyle=gr;g.fillRect(0,0,W,432);","const T=curTh;gr.addColorStop(0,T.as[0]);gr.addColorStop(1,T.as[1]);g.fillStyle=gr;g.fillRect(0,0,W,432);"),
 ("  g.strokeStyle='rgba(255,255,255,.16)';g.lineWidth=2;g.setLineDash([16,12]);","  gr=g.createLinearGradient(0,0,0,62);gr.addColorStop(0,T.sky[0]);gr.addColorStop(1,T.sky[1]);g.fillStyle=gr;g.fillRect(0,0,W,62);skyline(g,T.sk,0,6,400,56,T.sil,T.acc);gr=g.createLinearGradient(0,58,0,68);gr.addColorStop(0,'#4a4f58');gr.addColorStop(1,'#1c1f25');g.fillStyle=gr;g.fillRect(0,58,W,8);g.fillStyle='rgba(255,255,255,.18)';g.fillRect(0,58,W,1.2);g.save();g.font='800 46px \"Baloo 2\",sans-serif';g.textAlign='center';g.fillStyle='rgba(255,255,255,.05)';g.fillText(G.hoods.find(h=>h.th===T)?G.hoods.find(h=>h.th===T).tr.toLocaleUpperCase('tr'):G.event[save.lang][0].toLocaleUpperCase('tr'),W/2,250);g.restore();if(T.deco==='puddle')for(let i=0;i<9;i++){const px_=Math.random()*W,py_=90+Math.random()*320;const pg=g.createRadialGradient(px_,py_,2,px_,py_,30);pg.addColorStop(0,'rgba(150,180,210,.18)');pg.addColorStop(1,'rgba(150,180,210,0)');g.fillStyle=pg;g.beginPath();g.ellipse(px_,py_,34,10,0,0,7);g.fill()}\n  g.strokeStyle='rgba(255,255,255,.16)';g.lineWidth=2;g.setLineDash([16,12]);"),
 ("gr.addColorStop(0,'#e3d6bb');gr.addColorStop(1,'#cbbb9b');","gr.addColorStop(0,T.sw[0]);gr.addColorStop(1,T.sw[1]);"),
 ("gr.addColorStop(0,'#2f7de1');gr.addColorStop(1,'#1a4c94');rrg(g,-4,574","gr.addColorStop(0,T.sign[0]);gr.addColorStop(1,T.sign[1]);rrg(g,-4,574"),
 ("  gr=g.createRadialGradient(W/2,H*.45,H*.3,W/2,H*.5,H*.78);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(0,0,0,.38)');","  if(T.deco==='snow'){g.fillStyle='rgba(255,255,255,.92)';for(let x=-10;x<W;x+=26+Math.random()*20){g.beginPath();g.ellipse(x,583,16+Math.random()*10,5+Math.random()*3,0,0,7);g.fill()}for(let i=0;i<14;i++){g.beginPath();g.ellipse(Math.random()*W,430+Math.random()*4,10,3,0,0,7);g.fill()}}\n  gr=g.createRadialGradient(W/2,H*.45,H*.3,W/2,H*.5,H*.78);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(0,0,0,.38)');"),
 ("  drawBubbles();\n}","  weather();\n  drawBubbles();\n}"),
 ("f.t+=dt/.3;","f.t+=dt/.38;"),
 ("g.fillStyle='#2b3039';g.fillRect(0,478,W,104);","g.fillStyle=mix((T.lot||{c:T.as}).c[1],'b',.3);g.fillRect(0,478,W,104);"),
 ("const laneX=l=>(l+.5)*W/lanes.length;","const laneX=l=>26+(l+.5)*348/lanes.length;"),
 ("ctx.drawImage(bgSpr(),0,0,W,H);","ctx.drawImage(lotSpr(),0,0,W,H);ambLow();"),
 ("  weather();\n  drawBubbles();\n}","  ambHigh();\n  weather();\n  drawBubbles();\n}"),
 ("if(b.state==='toBay'){const X=bayX(b.bay),k=Math.min(1,dt*11);","if(b.state==='toBay'){const X=bayX(b.bay),k=Math.min(1,dt*9);b.rot=Math.max(-.45,Math.min(.45,-(X-b.x)*.008));"),
 ("b.x=X;b.y=BAY_Y;b.state='bay';","b.x=X;b.y=BAY_Y;b.rot=0;b.state='bay';"),
 ("if(b.y>452)b.y-=dt*420;else{b.y=452;b.x+=dt*(260+b.x)}","if(b.y>452)b.y-=dt*420;else{b.y=452;b.rot=(b.rot||0)+(-Math.PI/2-(b.rot||0))*Math.min(1,dt*9);b.x+=dt*(200+b.x);if(Math.random()<.6)SMOKE.push({x:b.x-36,y:b.y+3+Math.random()*5,vx:-34,vy:-10,r:3,t:0})}"),
 ("function drawBus(b,glow){","function drawBus(b,glow){if(b.rot&&Math.abs(b.rot)>.005){ctx.save();ctx.translate(b.x,b.y);ctx.rotate(b.rot);ctx.translate(-b.x,-b.y);const r=b.rot;b.rot=0;drawBus(b,glow);b.rot=r;ctx.restore();return}"),
 ("for(let i=n-1;i>=0;i--){const q=qPos(i),bob=i===0?Math.sin(clock*8)*1.5:0;drawPerson(q.x,q.y+bob,queue[i],i===0?1.15:1)}","for(let i=n-1;i>=0;i--){const q=qPos(i),bob=i===0?Math.sin(clock*8)*1.5:Math.sin(clock*2.2+i*1.7)*.9+(Math.sin(clock*.8+i*2.3)>.985?-3.5:0);drawPerson(q.x+Math.sin(clock*1.1+i*.9)*.7,q.y+bob,queue[i],i===0?1.15:1)}"),

 ("y=f.y0+(f.b.y-f.y0)*e-Math.sin(t*Math.PI)*60;drawPerson(x,y,f.p,1.1-t*.4)","y=f.y0+(f.b.y-f.y0)*e-Math.sin(t*Math.PI)*14-Math.abs(Math.sin(t*Math.PI*6))*5;ctx.fillStyle='rgba(0,0,0,.25)';ctx.beginPath();ctx.ellipse(x,f.y0+(f.b.y-f.y0)*e+9,8,3,0,0,7);ctx.fill();drawPerson(x,y,f.p,t>.78?Math.max(.2,1-(t-.78)*3.6):1)"),

 ("g.fillText(save.lang==='tr'?'DOLMUŞ':'DOLMUS',cx,t+25);","g.fillText(save.lang==='tr'?'DOLMUŞ':'DOLMUS',cx,t+25);if(cap>4){const bg2=g.createLinearGradient(0,t+17,0,t+27);bg2.addColorStop(0,'#6aa8f5');bg2.addColorStop(1,'#1a4c94');rrg(g,cx-16,t+17,32,10,3);g.fillStyle=bg2;g.fill();g.strokeStyle='#0e2f5e';g.lineWidth=1;g.stroke();g.fillStyle='#fff';g.fillText(save.lang==='tr'?'MİDİBÜS':'MIDIBUS',cx,t+25);g.strokeStyle='rgba(30,30,30,.6)';g.lineWidth=1.6;g.beginPath();g.moveTo(cx-14.5,t+31);g.lineTo(cx-14.5,b-25);g.moveTo(cx+14.5,t+31);g.lineTo(cx+14.5,b-25);for(let yy=t+33;yy<b-25;yy+=7){g.moveTo(cx-14.5,yy);g.lineTo(cx-11.5,yy);g.moveTo(cx+14.5,yy);g.lineTo(cx+11.5,yy)}g.stroke()}"),

 ("const TYPES=['n','n','n','n','teyze','taraftar','ogrenci'];","const TYPES=['n','n','n','n','teyze','taraftar','n'];const vcls=cap=>cap>6?2:cap>4?1:0;"),
 ("const busH=cap=>cap>4?90:78;","const busH=cap=>cap>6?112:cap>4?90:78;const busWS=cap=>cap>6?1.22:cap>4?1.14:1;"),
 ("+save.equip,68,112,g=>{","+save.equip,76,136,g=>{"),
 ("const c=COL[ci],bh=busH(cap),cx=34,cy=56,t=cy-bh/2,b=cy+bh/2;if(cap>4){g.translate(cx,0);g.scale(1.14,1);g.translate(-cx,0)}","const c=COL[ci],bh=busH(cap),cx=38,cy=68,t=cy-bh/2,b=cy+bh/2;if(cap>4){g.translate(cx,0);g.scale(busWS(cap),1);g.translate(-cx,0)}"),
 ("rrg(g,48-24*(cap>4?1.14:1),70-bh/2,48*(cap>4?1.14:1),bh,13)","rrg(g,48-24*busWS(cap),70-bh/2,48*busWS(cap),bh,13)"),
 ("(i%2?7:-7)*(b.cap>4?1.14:1)","(i%2?7:-7)*busWS(b.cap)"),
 ("if(cap>4){const bg2=g.createLinearGradient(0,t+17,0,t+27);bg2.addColorStop(0,'#6aa8f5');bg2.addColorStop(1,'#1a4c94');","if(cap>4){const B3=cap>6,bg2=g.createLinearGradient(0,t+17,0,t+27);bg2.addColorStop(0,B3?'#ff6a5e':'#6aa8f5');bg2.addColorStop(1,B3?'#9e211c':'#1a4c94');"),
 ("g.fillText(save.lang==='tr'?'MİDİBÜS':'MIDIBUS',cx,t+25);","g.fillText(B3?(save.lang==='tr'?'OTOBÜS':'CITY BUS'):(save.lang==='tr'?'MİDİBÜS':'MIDIBUS'),cx,t+25);"),
 ("g.strokeStyle='rgba(30,30,30,.6)';g.lineWidth=1.6;g.beginPath();g.moveTo(cx-14.5,t+31);","if(!B3){g.strokeStyle='rgba(30,30,30,.6)';g.lineWidth=1.6;g.beginPath();g.moveTo(cx-14.5,t+31);"),
 ("g.lineTo(cx+11.5,yy)}g.stroke()}","g.lineTo(cx+11.5,yy)}g.stroke()}else{g.fillStyle='#e9edf2';rrg(g,cx-12,t+3,24,9,2.5);g.fill();g.strokeStyle='rgba(0,0,0,.25)';g.lineWidth=.8;g.stroke();g.fillStyle='#9aa4af';for(let k=0;k<3;k++)g.fillRect(cx-9+k*6.5,t+5,4,5);g.fillStyle='rgba(255,255,255,.6)';rrg(g,cx-16.5,t+30,3.5,bh-56,1.5);g.fill();rrg(g,cx+13,t+30,3.5,bh-56,1.5);g.fill();g.fillStyle='rgba(0,0,0,.18)';for(let yy=t+34;yy<b-28;yy+=14)g.fillRect(cx-16.5,yy,3.5,1.2);}}"),
 ("const big=L.big&&Math.random()<.3;const b={col:pool[p++],cap:big?6:4,","const rr_=Math.random(),cp=L.bus&&rr_<.2?8:L.big&&rr_<.45?6:4;const b={col:pool[p++],cap:cp,"),
 ("big:i>=5,teyze:i>=10}}","big:i>=5,teyze:i>=10,bus:i>=13}}"),
 ("for(let i=0;i<b.cap;i++)ch.push({c:b.col,big:b.cap>4});","for(let i=0;i<b.cap;i++)ch.push({c:b.col,cl:vcls(b.cap)});"),
 ("queue=queue.map(c=>({col:c.c,big:c.big,type:c.big?'bavul':TY[","queue=queue.map(c=>({col:c.c,cls:c.cl,type:c.cl===1?'bavul':c.cl===2?'okul':TY["),
 ("(b.cap>4)===!!f.big","vcls(b.cap)===(f.cls||0)"),
 ("(b.cap>4)===!!front.big","vcls(b.cap)===(front.cls||0)"),
 ("if(p.type==='ogrenci'){rrg(g,cx-8,by-8,16,12,4);g.fillStyle='#363b46';g.fill();g.fillStyle='#4a505d';rrg(g,cx-6,by-6,12,4,2);g.fill()}","if(p.type==='okul'){rrg(g,cx-11.5,by-11,23,18,6);g.fillStyle=mix(c.c,'b',.42);g.fill();g.strokeStyle='rgba(0,0,0,.45)';g.lineWidth=1;g.stroke();g.fillStyle='#f5c518';rrg(g,cx-10,by+1.5,20,3.5,1.5);g.fill()}"),
 ("g.arc(sx+8,sy+14.5,1.3,0,7);g.fill()}","g.arc(sx+8,sy+14.5,1.3,0,7);g.fill()}if(p.type==='okul'){g.strokeStyle='#f5c518';g.lineWidth=1.7;g.beginPath();g.moveTo(cx-5.5,by-7);g.lineTo(cx-4,by+6);g.moveTo(cx+5.5,by-7);g.lineTo(cx+4,by+6);g.stroke();g.fillStyle=c.c;g.beginPath();g.arc(cx,hy-1.5,7,Math.PI,0);g.fill();g.strokeStyle=c.d;g.lineWidth=1;g.stroke();g.fillStyle=mix(c.c,'b',.3);g.beginPath();g.ellipse(cx+4.5,hy-1.2,6.2,1.9,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(cx,hy-7.5,1.4,0,7);g.fill()}"),
 ("lanes.forEach((ln,l)=>ln.forEach((b,i)=>{const tx_=laneX(l),ty=LOT_FRONT-i*sp;b.x+=(tx_-b.x)*Math.min(1,dt*9);b.y+=(ty-b.y)*Math.min(1,dt*9)}));","lanes.forEach((ln,l)=>{if(!ln.length)return;let tot=0;for(let i=1;i<ln.length;i++)tot+=busH(ln[i-1].cap)/2+busH(ln[i].cap)/2+4;const f0=busH(ln[0].cap)/2,fl=busH(ln[ln.length-1].cap)/2,f=tot>0?Math.min(1,(424-f0-70-fl)/tot):1;let yy=424-f0;ln.forEach((b,i)=>{if(i)yy-=(busH(ln[i-1].cap)/2+busH(b.cap)/2+4)*f;const tx_=laneX(l);b.x+=(tx_-b.x)*Math.min(1,dt*9);b.y+=(yy-b.y)*Math.min(1,dt*9)})});"),
 ("for(let i=0;i<ch.length;i++){const j=Math.min(ch.length-1,i+Math.floor(Math.random()*5));","for(let i=0;i<ch.length;i++){const j=Math.min(ch.length-1,i+Math.floor(Math.random()*L.mix));"),
 ("big:i>=5,teyze:i>=10,bus:i>=13}}","big:i>=5,teyze:i>=10,bus:i>=13,mix:2+Math.floor(i/10)+(hard&&i<20?1:0)}}"),
 ("bays=[null,null,null,null];","bays=[null,null,null];"),
]
inecek_p+=[("g.fillStyle=gr;g.fillRect(x+1,y+1,42,28);g.fillStyle='rgba(255,255,255,.25)';g.fillRect(x+1,y+1,42,1.5);g.fillStyle='rgba(0,0,0,.08)';g.fillRect(x+1,y+27.5,42,1.5)}","g.fillStyle=gr;g.fillRect(x+1,y+1,42,28);g.fillStyle='rgba(255,255,255,.25)';g.fillRect(x+1,y+1,42,1.5);g.fillStyle='rgba(0,0,0,.08)';g.fillRect(x+1,y+27.5,42,1.5)}streetDeco(g,T);")]
build('/home/claude/inecek-var/v2.html','/home/claude/inecek-var/index.html',
 '--a1:#ffe066;--a:#f5c518;--a2:#e0ad00;--ash:#a07e00;--atx:#3a2a00;--m1:#1d2532;--m2:#141a23;--c1:#2a3342;--c2:#171c25',inecek_glue,inecek_p)
print('inecek ok')

# ---------------- Çay Ocağı ----------------
GLASS='<svg viewBox="0 0 120 120"><ellipse cx="60" cy="108" rx="44" ry="10" fill="#000" opacity=".35"/><ellipse cx="60" cy="102" rx="44" ry="11" fill="#c8332f"/><ellipse cx="60" cy="99" rx="44" ry="11" fill="#e8504a"/><path d="M36 14 H84 Q83 34 72 48 Q68 54 70 62 Q74 78 76 94 H44 Q46 78 50 62 Q52 54 48 48 Q37 34 36 14Z" fill="#fff" opacity=".3"/><path d="M39 26 H81 Q79 38 70 48 Q66 54 68 62 Q72 78 74 92 H46 Q48 78 52 62 Q54 54 50 48 Q41 38 39 26Z" fill="#a8240f"/><path d="M42 18 Q44 40 54 50" stroke="#fff" stroke-width="4" fill="none" opacity=".5" stroke-linecap="round"/><path d="M36 14 H84" stroke="#f1cf6a" stroke-width="3"/></svg>'
cay_glue=r'''
const G={
 hoods:[
 {tr:'Rize',sub:'Çayın memleketi',en:'The homeland of tea',c:'#3f9b3a',th:{id:'rize',mus:'rize',wood:['#3b2416','#5a3820'],cloth:['#3f9b3a','#f3f6ee','check'],tray:['#fbe6a6','#d9b25a','#9c7428'],wx:'rain',tint:'rgba(30,60,70,.10)'}},
 {tr:'Trabzon',sub:'Uzungöl kıyısında demlik',en:'A teapot by Lake Uzungöl',c:'#2f7de1',th:{id:'trb',mus:'trabzon',wood:['#2e2a26','#4a3f36'],cloth:['#2f7de1','#f2f5fa','check'],tray:['#ffffff','#c9d1da','#7d8794'],tint:'rgba(190,200,215,.10)',wx:'rain'}},
 {tr:'Kızılay',sub:'Ankara kıraathanesi',en:'An Ankara coffeehouse',c:'#c8332f',th:{id:'kzl',mus:'ankara',wood:['#3a2418','#553422'],cloth:['#c8332f','#f6eee8','check'],tray:['#ffffff','#c9d1da','#7d8794'],wx:'snow',tint:'rgba(210,225,255,.06)'}},
 {tr:'Emirgan',sub:'Boğaz manzaralı çay bahçesi',en:'Tea garden over the Bosphorus',c:'#e45a9c',th:{id:'emg',mus:'istanbul',wood:['#6b4a2e','#8a6440'],tray:['#fbe6a6','#d9b25a','#9c7428'],wx:'petal'}},
 {tr:'Kemeraltı',sub:'Çarşıda tavşan kanı',en:'Strong tea in the bazaar',c:'#f0a43a',th:{id:'kmr',mus:'izmir',wood:['#3b2416','#5a3820'],cloth:['#b8322a','#e89a3a','kilim'],tray:['#ffc9a0','#d07a45','#8a4420'],wx:'dust',tint:'rgba(255,170,80,.07)'}},
 {tr:'Kaleiçi',sub:'Antalya\'da akşam çayı',en:'Evening tea in Antalya',c:'#7b4ad0',th:{id:'klc',mus:'antalya',wood:['#3b2416','#5a3820'],cloth:['#1f6fb5','#f4f0e6','tile'],tray:['#fbe6a6','#d9b25a','#9c7428'],tint:'rgba(255,120,60,.09)'}}],
 evTh:{id:'cev',mus:'event',wood:['#3b2416','#5a3820'],cloth:['#3f9b3a','#e8f3d8','check'],tray:['#ffc9a0','#d07a45','#8a4420'],wx:'leaf'},
 ranks:[[0,'Çaycı Çırağı','Apprentice'],[150,'Bardakçı','Glass Boy'],[400,'Çaycı','Tea Maker'],[900,'Ocakçı','Stove Keeper'],[1800,'Demlik Ustası','Brew Master'],[3500,'Çay Ağası','Tea Lord']],
 t:{tr:{stop:'Masa',zone:'Şehir',unit:'bardak',verb:'bardak çay servis ettin',soon:'Yeni şehirler · Yakında',allDone:'Bütün şehirlere çay yetişti! Yenileri yakında.',next:'Sonraki masa'},en:{stop:'Table',zone:'City',unit:'glasses',verb:'glasses of tea served',soon:'New cities · Soon',allDone:'Every city got its tea! More coming soon.',next:'Next table'}},
 feat:{5:{tr:['Yeni: Duble bardak ve semaver!','Kulplu duble bardaklar sadece semaverden dolar. Normal ince belli bardaklar çaydanlıktan. Renk de tutmalı!'],en:['New: Double mugs & samovar!','Handled double mugs only fill from a samovar. Tulip glasses fill from teapots. Colours must match too!']},8:{tr:['Yeni çay: Kuşburnu!','Pembe kuşburnu çayı menüye girdi.'],en:['New tea: Rosehip!','Pink rosehip tea joins the menu.']},13:{tr:['Yeni: Türk kahvesi!','Küçük kulplu kahve fincanları sadece bakır cezveden dolar. Çaydanlık ve semaver kahve yapamaz!'],en:['New: Turkish coffee!','Small coffee cups only fill from the copper cezve. Teapots and samovars cannot make coffee!']},12:{tr:['Yeni çay: Hibisküs!','Mor hibisküs geldi. Artık altı çeşit çay var.'],en:['New tea: Hibiscus!','Purple hibiscus arrives. Six teas now.']}},
 token:'GLASSSVG',road:['#2a1d16','#4a3a30','#f0a43a'],overlays:['menu','win','lose'],sayY:260,
 mapSound:()=>{clink(1);setTimeout(()=>clink(1.2),150)}
};
CAY_EXTRA
function gameGen(i){gen(i)}
function hud(){hudLvl();$('coins').textContent=save.coins;$('mute').style.opacity=save.mute?.4:1;const dis=save.coins<100||tray.length>=7;$('boost').disabled=dis;$('boost').style.opacity=dis?.45:1}
function texts(){const t=tx();document.documentElement.lang=save.lang;$('mSub').textContent=t.sub;$('bPlay').textContent=t.play;$('bLang').textContent=t.lang;$('wTitle').textContent=t.win;$('lTitle').textContent=t.lose;$('lSub').textContent=t.loseSub;$('bExtra').textContent=t.extra;$('bAd').textContent=t.ad;$('bRetry').textContent=t.retry;$('boost').textContent=t.boost;progTexts();hud()}
function finish(won){
  if(won){winLevel(helps===0?3:helps===1?2:1);return}
  state='lose';onLose(grid.flat().filter(c=>c.st!=='gone').length);snd(220,.5,'sawtooth',.07,.5);texts();$('bExtra').disabled=save.coins<100||tray.length>=7;$('bAd').disabled=adUsed||tray.length>=7;setTimeout(()=>show('lose',true),300);store();hud();
}
function addSlot(){if(tray.length>=7)return false;tray.push(null);helps++;if(pending){const i=tray.indexOf(null);tray[i]=pending;pending.state='toTray';pending=null}return true}
cv.addEventListener('pointerdown',e=>{unlock();if(state!=='play')return;const r=cv.getBoundingClientRect();if($('tip').style.opacity!=='0'){$('tip').style.opacity=0;setTimeout(()=>show('tip',false),400)}tap((e.clientX-r.left)/S,(e.clientY-r.top)/S)});
$('bRetry').onclick=()=>startLevel(cur);
$('bExtra').onclick=()=>{if(save.coins<100)return;if(addSlot()){save.coins-=100;store()}state='play';show('lose',false);hud()};
$('bAd').onclick=()=>{adUsed=true;addSlot();state='play';show('lose',false);hud()};
$('boost').onclick=()=>{if(save.coins<100||tray.length>=7||state!=='play')return;unlock();save.coins-=100;store();addSlot();snd(700,.1,'triangle',.1,1.5);hud()};
$('mute').onclick=()=>{save.mute=!save.mute;store();hud()};
function cayShelf(){return spr('cshelf',W,26,g=>{let gr=g.createLinearGradient(0,0,0,6);gr.addColorStop(0,'#7a5232');gr.addColorStop(1,'#5a3a22');g.fillStyle=gr;g.fillRect(0,0,W,6);g.fillStyle='rgba(255,220,180,.3)';g.fillRect(0,0,W,1);gr=g.createLinearGradient(0,6,0,13);gr.addColorStop(0,'#3e2616');gr.addColorStop(1,'#22140b');g.fillStyle=gr;g.fillRect(0,6,W,7);gr=g.createLinearGradient(0,13,0,26);gr.addColorStop(0,'rgba(0,0,0,.45)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(0,13,W,13)})}
'''.replace('GLASSSVG',GLASS).replace('CAY_EXTRA',extras.cay_extra)
cay_p=[
 ("const LV=[{n:5,k:3,nc:3},{n:6,k:3,nc:3},{n:6,k:4,nc:4},{n:7,k:5,nc:4},{n:8,k:6,nc:4}];","function lvCfg(i){const hard=i%5===4;return{n:Math.min(8,5+Math.floor(i/5)+(hard?1:0)),k:Math.min(6,3+Math.floor(i/4)+(hard?1:0)),nc:i<6?3:4}}"),
 ("const L=LV[Math.min(idx,LV.length-1)],hard=idx>=LV.length;\n  N=L.n+(hard?1:0);","const L=lvCfg(idx);\n  N=L.n;"),
 ("c.st='gone';earned++;","c.st='gone';earned++;levelPax++;"),
 ("shake={k:from,t:.35};snd(140,.16,'sawtooth',.05);","shake={k:from,t:.35};snd(140,.16,'sawtooth',.05);buzz(30);"),
 ("p.state='enter';p.s=0;p.key=-1;movers.push(p);","p.state='enter';p.s=0;p.key=-1;movers.push(p);buzz(8);"),
 ("if(p.ammo<=0&&p.pour<=0){belt.splice(i,1);puff(p.x,p.y,'#fff',10,60);clink(1.2)}","if(p.ammo<=0&&p.pour<=0){belt.splice(i,1);puff(p.x,p.y,'#fff',10,60);clink(1.2);comboHit();buzz(15)}"),
 ("function glassSpr(ci,full){const sz=Math.round(cs);return spr('gl'+ci+full+sz","function glassSpr(ci,full){const sz=Math.round(cs);return spr('gl'+ci+full+sz+save.equip"),
 ("g.strokeStyle='#f1cf6a';g.lineWidth=1;","g.strokeStyle=RIM();g.lineWidth=1;"),
 ("g.strokeStyle='#e8c25a';","g.strokeStyle=RIM();"),
 ("g.fillStyle='rgba(255,255,255,.4)';rrg(g,x+s*.17,y-h*.7,s*.03,h*.4,s*.02);g.fill();","g.fillStyle='rgba(255,255,255,.4)';rrg(g,x+s*.17,y-h*.7,s*.03,h*.4,s*.02);g.fill();"+extras.cay_motif),
 ("function lvCfg(i){const hard=i%5===4;return{n:Math.min(8,5+Math.floor(i/5)+(hard?1:0)),k:Math.min(6,3+Math.floor(i/4)+(hard?1:0)),nc:i<6?3:4}}","function lvCfg(i){const hard=i%5===4;return{n:Math.min(8,5+Math.floor(i/5)+(hard?1:0)),k:Math.min(6,3+Math.floor(i/4)+(hard?1:0)),nc:i<6?3:4,big:i>=5}}"),
 ("seeds.push({x:Math.random()*N,y:Math.random()*N,c:i%k});","seeds.push({x:Math.random()*N,y:Math.random()*N,c:i%k,b:L.big&&(i===k||Math.random()<.28)});"),
 ("grid=[];const cnt=new Array(k).fill(0);","grid=[];const cnt={};"),
 ("const col=seeds[best].c;cnt[col]++;row.push({col,","const col=seeds[best].c,bg=!!seeds[best].b,kk=col+'_'+(bg?1:0);cnt[kk]=(cnt[kk]||0)+1;row.push({col,big:bg,"),
 ("cnt.forEach((n,c)=>{while(n>0){let a=Math.min(n,ri(6,10));if(n-a>0&&n-a<4)a=n;pots.push({col:c,","Object.entries(cnt).forEach(([kk,n])=>{const c=+kk.split('_')[0],bg=kk.endsWith('_1');while(n>0){let a=Math.min(n,ri(6,10));if(n-a>0&&n-a<4)a=n;pots.push({col:c,big:bg,"),
 ("if(!cell||cell.st!=='full'||cell.col!==p.col)return;","if(!cell||cell.st!=='full'||cell.col!==p.col||!!cell.big!==!!p.big)return;"),
 ("blit(glassSpr(c.col,1),x,y,","blit((c.big?dubleSpr:glassSpr)(c.col,1),x,y,"),
 ("else blit(glassSpr(c.col,0),x,y);","else blit((c.big?dubleSpr:glassSpr)(c.col,0),x,y);"),
 ("blit(potSpr(p.col),0,0,1.12)","blit((p.big?semSpr:potSpr)(p.col),0,0,1.12)"),
 ("blit(potSpr(p.col),p.x,p.y,1.12)","blit((p.big?semSpr:potSpr)(p.col),p.x,p.y,1.12)"),
 ("function bgSpr(){return spr('bg'+N+'_'+tray.length+'_'+cols.length+save.lang","function bgSpr(){return spr('bg'+N+'_'+tray.length+'_'+cols.length+save.lang+curTh.id"),
 ("gr.addColorStop(0,'#3b2416');gr.addColorStop(1,'#5a3820');g.fillStyle=gr;g.fillRect(0,0,W,440);","const T=curTh;gr.addColorStop(0,T.wood[0]);gr.addColorStop(1,T.wood[1]);g.fillStyle=gr;g.fillRect(0,0,W,440);"),
 ("  g.save();g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=16;g.shadowOffsetY=6;rrg(g,X1-24","  if(T.cloth){const[ca,cb,kind]=T.cloth;g.save();g.globalAlpha=.88;g.fillStyle=cb;g.fillRect(0,0,W,440);g.fillStyle=ca;if(kind==='check'){for(let x=0;x<W;x+=24)g.fillRect(x,0,12,440);g.globalAlpha=.45;for(let y=0;y<440;y+=24)g.fillRect(0,y,W,12)}else if(kind==='kilim'){for(let y=0;y<440;y+=40)for(let x=(y/40%2)*20-20;x<W;x+=40){g.beginPath();g.moveTo(x,y+20);g.lineTo(x+20,y);g.lineTo(x+40,y+20);g.lineTo(x+20,y+40);g.fill()}g.fillStyle='#f3e2bf';for(let y=0;y<440;y+=40)for(let x=(y/40%2)*20-20;x<W;x+=40)g.fillRect(x+17,y+17,6,6)}else{g.strokeStyle=ca;g.lineWidth=2.2;for(let y=0;y<440;y+=40)for(let x=0;x<W;x+=40){g.beginPath();g.arc(x+20,y+20,12,0,7);g.moveTo(x+20,y+6);g.lineTo(x+20,y+34);g.moveTo(x+6,y+20);g.lineTo(x+34,y+20);g.stroke()}}g.restore();g.fillStyle='rgba(0,0,0,.18)';g.fillRect(0,0,W,440)}\n  g.save();g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=16;g.shadowOffsetY=6;rrg(g,X1-24"),
 ("gr.addColorStop(0,'#fbe6a6');gr.addColorStop(.55,'#d9b25a');gr.addColorStop(1,'#9c7428');","gr.addColorStop(0,T.tray[0]);gr.addColorStop(.55,T.tray[1]);gr.addColorStop(1,T.tray[2]);"),
 ("  drawBubbles();\n}","  weather();\n  drawBubbles();\n}"),
 ("p.state='enter';p.s=0;p.key=-1;movers.push(p);","p.state='enter';p.s=0;p.key=-1;p.mt=0;p.mx=p.x;p.my=p.y;movers.push(p);"),
 ("for(let i=movers.length-1;i>=0;i--){const p=movers[i];const k=Math.min(1,dt*14);p.x+=(X1-p.x)*k;p.y+=(Y2-p.y)*k;if(Math.abs(p.x-X1)+Math.abs(p.y-Y2)<3){","for(let i=movers.length-1;i>=0;i--){const p=movers[i];p.mt=(p.mt||0)+dt/.36;const e=p.mt>=1?1:1-Math.pow(1-p.mt,3);p.x=p.mx+(X1-p.mx)*e;p.y=p.my+(Y2-p.my)*e-Math.sin(e*Math.PI)*10;if(p.mt>=1){"),
 ("if(c.st==='fill'){c.t+=dt;if(c.t>.42){","if(c.st==='fill'){c.t+=dt;if(c.t>.62){"),
 ("if(c.st==='fill'){const t=c.t/.42;ctx.globalAlpha=t>.75?Math.max(0,1-(t-.75)*4):1;blit((c.big?dubleSpr:glassSpr)(c.col,1),x,y,1+Math.sin(t*Math.PI)*.18);ctx.globalAlpha=1}","if(c.st==='fill'){const t=c.t/.62,F=c.big?dubleSpr:glassSpr;if(t<.6){const s0=F(c.col,0),s1=F(c.col,1),f=t/.6;blit(s0,x,y);ctx.save();ctx.beginPath();ctx.rect(x-s1.w/2,y+s1.h*.42-s1.h*.84*f,s1.w,s1.h*.84*f+s1.h*.1);ctx.clip();blit(s1,x,y);ctx.restore()}else{const u=(t-.6)/.4;if(!c.st2){c.st2=1;puff(x,y-cs*.4,'rgba(255,255,255,.75)',4,50)}ctx.globalAlpha=u>.45?Math.max(0,1-(u-.45)*1.9):1;blit(F(c.col,1),x,y,1+Math.sin(u*Math.PI)*.16);ctx.globalAlpha=1}}"),
 ("  cols.forEach((cl,i)=>{for(let j=Math.min(cl.length,5)-1;","  for(let j=0;j<5;j++)ctx.drawImage(cayShelf(),0,COL_Y+j*COL_SP+17,W,26);\n  cols.forEach((cl,i)=>{for(let j=Math.min(cl.length,5)-1;"),


 ("nc:i<6?3:4,big:i>=5}}","nc:i<6?3:4,big:i>=5,cof:i>=13}}"),
 ("seeds.push({x:Math.random()*N,y:Math.random()*N,c:i%k,b:L.big&&(i===k||Math.random()<.28)});","seeds.push({x:Math.random()*N,y:Math.random()*N,c:i%k,b:L.cof&&(i===k+1||Math.random()<.18)?2:L.big&&(i===k||Math.random()<.26)?1:0});"),
 ("const col=seeds[best].c,bg=!!seeds[best].b,kk=col+'_'+(bg?1:0);","const col=seeds[best].c,bg=seeds[best].b||0,kk=col+'_'+bg;"),
 ("const c=+kk.split('_')[0],bg=kk.endsWith('_1');","const c=+kk.split('_')[0],bg=+kk.split('_')[1];"),
 ("||!!cell.big!==!!p.big","||(cell.big||0)!==(p.big||0)"),
 ("F=c.big?dubleSpr:glassSpr","F=c.big===2?fincanSpr:c.big?dubleSpr:glassSpr"),
 ("else blit((c.big?dubleSpr:glassSpr)(c.col,0),x,y);","else blit((c.big===2?fincanSpr:c.big?dubleSpr:glassSpr)(c.col,0),x,y);"),
 ("(p.big?semSpr:potSpr)(p.col),0,0,1.12)","(p.big===2?cezveSpr:p.big?semSpr:potSpr)(p.col),0,0,1.12)"),
 ("(p.big?semSpr:potSpr)(p.col),p.x,p.y,1.12)","(p.big===2?cezveSpr:p.big?semSpr:potSpr)(p.col),p.x,p.y,1.12)"),
 ("const TRAY_Y=470,COL_Y=560,COL_SP=52,SPEED=230,MAXBELT=5;","const TRAY_Y=470,COL_Y=560,COL_SP=52,SPEED=230;let MAXBELT=5;"),
 ("tray=new Array(5).fill(null);","tray=new Array(L.tray).fill(null);MAXBELT=L.belt;"),
 ("for(let i=0;i<k*2+1;i++)seeds.push","for(let i=0;i<k*L.sd+1;i++)seeds.push"),
 ("let a=Math.min(n,ri(6,10));","let a=Math.min(n,ri(L.a0,L.a1));"),
 ("nc:i<6?3:4,big:i>=5,cof:i>=13}}","nc:i<6?3:4,big:i>=5,cof:i>=13,tray:Math.max(3,(i<3?5:i<20?4:3)-(hard&&i>4?1:0)),belt:i<3?5:4,sd:(i<3?2:i<20?3:4)+(hard?1:0),a0:i<3?6:8,a1:i<3?10:i<10?12:14}}"),
]
cay_p+=[("g.save();g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=16;g.shadowOffsetY=6;rrg(g,X1-24","cayCloth(g,T);g.save();g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=16;g.shadowOffsetY=6;rrg(g,X1-24"),
 ("gr=g.createLinearGradient(0,436,0,446);gr.addColorStop(0,'#a87445');gr.addColorStop(1,'#5a361c');","gr=g.createLinearGradient(0,436,0,446);gr.addColorStop(0,'#f0cf7a');gr.addColorStop(.45,'#b8832c');gr.addColorStop(1,'#5a3a10');"),
 ("gr=g.createLinearGradient(0,446,0,H);gr.addColorStop(0,'#2f2a28');gr.addColorStop(1,'#1c1817');g.fillStyle=gr;g.fillRect(0,446,W,H-446);","cayTiles(g,446,512);"),
 ("for(let i=0;i<14;i++){g.strokeStyle='rgba(255,255,255,.04)'","if(0)for(let i=0;i<14;i++){g.strokeStyle='rgba(255,255,255,.04)'"),
 ("g.fillStyle='#161211';g.fillRect(0,512,W,H-512);g.fillStyle=gr;g.fillRect(0,512,W,8);","cayCab(g,T);"),
 ("for(let i=0;i<cols.length;i++){const x=(i+.5)*W/cols.length;gr=g.createLinearGradient(0,520,0,H);","if(0)for(let i=0;i<cols.length;i++){const x=(i+.5)*W/cols.length;gr=g.createLinearGradient(0,520,0,H);"),
]
build('/home/claude/cay-ocagi/v3.html','/home/claude/cay-ocagi/index.html',
 '--a1:#ffd08a;--a:#f0a43a;--a2:#d98a1c;--ash:#a0600e;--atx:#2a1500;--m1:#2a1a12;--m2:#160e0a;--c1:#3a2a22;--c2:#1c120d',cay_glue,cay_p)
print('cay ok')

# ---------------- Simitçi ----------------
SIMIT='<svg viewBox="0 0 210 210"><ellipse cx="105" cy="196" rx="70" ry="9" fill="#000" opacity=".4"/><circle cx="105" cy="100" r="86" fill="#b9652a"/><circle cx="105" cy="100" r="86" fill="none" stroke="#8a4416" stroke-width="5"/><path d="M30 70 Q105 -10 180 70" stroke="#e6a35a" stroke-width="14" fill="none" stroke-linecap="round" opacity=".55"/><circle cx="105" cy="100" r="36" fill="#1c2f44"/><circle cx="105" cy="100" r="36" fill="none" stroke="#7a3a12" stroke-width="5"/><g fill="#f6e3b8"><ellipse cx="50" cy="60" rx="5" ry="3"/><ellipse cx="72" cy="38" rx="5" ry="3"/><ellipse cx="140" cy="36" rx="5" ry="3"/><ellipse cx="164" cy="64" rx="5" ry="3"/><ellipse cx="170" cy="110" rx="5" ry="3"/><ellipse cx="150" cy="156" rx="5" ry="3"/><ellipse cx="100" cy="176" rx="5" ry="3"/><ellipse cx="56" cy="150" rx="5" ry="3"/><ellipse cx="34" cy="106" rx="5" ry="3"/></g></svg>'
simit_glue=r'''
const G={
 hoods:[
 {tr:'İstanbul',sub:'Karaköy iskelesinde ilk tezgah',en:'First stall at Karaköy pier',c:'#d63a2f',th:{id:'ist',mus:'istanbul',sk:'istanbul',sky:['#2d74b8','#7db8e4','#f4d6a8'],sun:[320,150,'rgba(255,240,190,.95)','rgba(255,230,160,.6)'],cl:.95,far:'#8fa6c4',sil:'#4b5f80',sea:['#2a6ea6','#174b77'],wood:['#9a6a3e','#6e4524']}},
 {tr:'Ankara',sub:'Ulus\'ta sıcak Ankara simidi',en:'Hot Ankara simit in Ulus',c:'#5b7ba6',th:{id:'ank',mus:'ankara',sk:'ankara',sky:['#7d90a6','#c3ccd6','#e8ecf0'],sun:[90,120,'rgba(255,255,255,.7)','rgba(255,255,255,.3)'],cl:.9,far:'#a9b6c4',sil:'#55647a',acc:'#cfd8e2',ground:['#eef2f6','#c9d2dc'],wood:['#8a6a4e','#5e4530'],wx:'snow',tint:'rgba(210,225,255,.05)'}},
 {tr:'İzmir',sub:'Kordon\'da gevrek akşamı',en:'Gevrek evening on the Kordon',c:'#ff8a2a',th:{id:'izm',mus:'izmir',sk:'izmir',sky:['#5a3a7a','#e8706a','#ffc27a'],sun:[200,205,'rgba(255,200,120,.95)','rgba(255,160,90,.5)'],cl:.45,far:'#9a6a8a',sil:'#3a2440',sea:['#6a4a8a','#3a2a5a'],wood:['#9a5e3a','#6a3a20'],tint:'rgba(255,120,80,.06)'}},
 {tr:'Bursa',sub:'Ulu Cami önünde sonbahar',en:'Autumn by the Grand Mosque',c:'#2fb36b',th:{id:'brs',mus:'bursa',sk:'bursa',sky:['#4a9ad8','#a8d6f2','#eef6e6'],sun:[70,110,'rgba(255,250,220,.9)','rgba(255,245,200,.4)'],cl:.85,far:'#9ab8a0',sil:'#4a6a5a',acc:'#ffffff',ground:['#8ab86a','#5a8a46'],wood:['#a2703f','#71492a'],wx:'leaf'}},
 {tr:'Trabzon',sub:'Meydan\'da yağmurlu sabah',en:'Rainy morning at the Meydan',c:'#3a8a6a',th:{id:'trb',mus:'trabzon',sk:'trabzon',sky:['#5f7280','#93a5b0','#c0ccd2'],sun:[300,100,'rgba(255,255,255,.35)','rgba(255,255,255,.12)'],cl:.7,far:'#7a9a88',sil:'#2f5a3c',acc:'#e9e2d2',sea:['#4a6a70','#2a4a50'],wood:['#7a5a40','#4e3826'],wx:'rain',tint:'rgba(30,60,80,.12)'}},
 {tr:'Antalya',sub:'Kaleiçi\'nde güneşli öğlen',en:'Sunny noon in Kaleiçi',c:'#1fb5c0',th:{id:'ant',mus:'antalya',sk:'antalya',sky:['#1a8ad8','#6cc8f0','#e0f6ff'],sun:[330,90,'rgba(255,250,210,1)','rgba(255,240,170,.6)'],cl:.8,far:'#8ab8d0',sil:'#3a6a88',sea:['#1fb5c0','#0f7a9a'],wood:['#b07a45','#7e5028'],wx:'dust'}}],
 evTh:{id:'sev',mus:'event',sk:'istanbul',sky:['#f08a5a','#ffc98a','#fff0d0'],sun:[90,170,'rgba(255,220,150,1)','rgba(255,200,120,.6)'],cl:.6,far:'#c99a8a',sil:'#6a3a3a',sea:['#e08a6a','#8a4a5a'],wood:['#9a6a3e','#6e4524'],wx:'petal'},
 ranks:[[0,'Çırak','Apprentice'],[100,'Tablacı','Tray Carrier'],[300,'Simitçi','Simit Seller'],[700,'Fırıncı','Baker'],[1500,'Usta Fırıncı','Master Baker'],[3000,'Efsane','Legend']],
 t:{tr:{stop:'Tezgah',zone:'Şehir',unit:'simit',verb:'simit sattın',soon:'Yeni şehirler · Yakında',allDone:'Bütün şehirler doydu! Yenileri yakında.',next:'Sonraki tezgah'},en:{stop:'Stall',zone:'City',unit:'simits',verb:'simits sold',soon:'New cities · Soon',allDone:'Every city is fed! More coming soon.',next:'Next stall'}},
 feat:{5:{tr:['Yeni: Büyük halka ve kalın sırık!','Büyük halkalar sadece pirinç bilezikli kalın sırığa takılır. Küçükler her sırığa olur.'],en:['New: Big rings & thick poles!','Big rings only fit thick poles with brass bands. Small rings fit any pole.']},8:{tr:['Gizli simitler!','Bazı simitler kese kağıdına sarılı gelir. Üstündekini kaldırınca ne olduğu ortaya çıkar. Dikkatli planla!'],en:['Hidden simits!','Some simits come wrapped in paper. Lift the one above to reveal what it is. Plan carefully!']},13:{tr:['Yeni: Kokteyl simit ve şiş!','Minik kokteyl simitler sadece ince metal şişe takılır. Şişe de başka simit takılmaz!'],en:['New: Cocktail simits & skewers!','Tiny cocktail simits only fit the thin metal skewer, and nothing else fits on it!']},12:{tr:['Yeni: Kurabiye halka!','Renkli şekerli kurabiyeler tezgahta.'],en:['New: Cookie rings!','Sprinkled cookie rings hit the stall.']},16:{tr:['Yeni: Kekikli simit!','Yedinci çeşit geldi. Sırıklar kalabalık!'],en:['New: Thyme simit!','A seventh kind. The poles get crowded!']}},
 token:'SIMITSVG',road:['#5a3418','#8a5a30','#fff3d6'],overlays:['menu','win','stuck'],sayY:300,
 mapSound:()=>{snd(660,.1,'triangle',.08);snd(880,.12,'triangle',.08,0,.1)}
};
SIMIT_EXTRA
function gameGen(i){gen(i)}
function hud(){hudLvl();$('coins').textContent=save.coins;$('mute').style.opacity=save.mute?.4:1;$('undo').textContent='↶ '+(freeUndo>0?freeUndo:'20');const dis=save.coins<100||extraUsed;$('boost').disabled=dis;$('boost').style.opacity=dis?.45:1}
function texts(){const t=tx();document.documentElement.lang=save.lang;$('mSub').textContent=t.sub;$('bPlay').textContent=t.play;$('bLang').textContent=t.lang;$('wTitle').textContent=t.win;$('sTitle').textContent=t.stuck;$('sSub').textContent=t.stuckSub;$('bExtra').textContent=t.extra;$('bAd').textContent=t.ad;$('bUndo2').textContent=t.undo;$('bRetry').textContent=t.retry;$('boost').textContent=t.boost;$('bExtra').disabled=save.coins<100||extraUsed;$('bAd').disabled=adUsed;progTexts();hud()}
function finish(){levelPax=k*CAP;let st=moves<=k*5?3:moves<=k*7?2:1;if(helps>0)st=Math.min(st,helps===1?2:1);winLevel(st)}
cv.addEventListener('pointerdown',e=>{unlock();if(state!=='play')return;const r=cv.getBoundingClientRect();if($('tip').style.opacity!=='0'){$('tip').style.opacity=0;setTimeout(()=>show('tip',false),400)}tap((e.clientX-r.left)/S,(e.clientY-r.top)/S)});
$('bRetry').onclick=()=>startLevel(cur);
$('undo').onclick=()=>{unlock();if(state==='play')undo();hud()};
$('bUndo2').onclick=()=>{state='play';if(undo())show('stuck',false);else state='stuck';hud()};
$('bExtra').onclick=()=>{if(save.coins<100||extraUsed)return;save.coins-=100;extraUsed=true;helps++;addPole();store();state='play';show('stuck',false);hud()};
$('bAd').onclick=()=>{adUsed=true;helps++;addPole();state='play';show('stuck',false);texts()};
$('boost').onclick=()=>{if(save.coins<100||extraUsed||state!=='play')return;unlock();save.coins-=100;extraUsed=true;helps++;addPole();store();snd(700,.1,'triangle',.1,1.5);hud()};
$('mute').onclick=()=>{save.mute=!save.mute;store();hud()};
function shelfSpr(){return spr('shelf'+curTh.id,W,52,g=>{const T=curTh,w0=T.wood[0],w1=T.wood[1];let gr=g.createLinearGradient(0,30,0,52);gr.addColorStop(0,'rgba(0,0,0,.4)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(0,30,W,22);gr=g.createLinearGradient(0,4,0,16);gr.addColorStop(0,mix(w0,'w',.28));gr.addColorStop(1,mix(w0,'w',.08));g.fillStyle=gr;g.fillRect(0,4,W,12);g.fillStyle='rgba(255,240,210,.35)';g.fillRect(0,4,W,1.4);gr=g.createLinearGradient(0,16,0,32);gr.addColorStop(0,mix(w1,'b',.05));gr.addColorStop(1,mix(w1,'b',.35));g.fillStyle=gr;g.fillRect(0,16,W,16);g.strokeStyle='rgba(40,20,5,.25)';g.lineWidth=.8;for(let i=0;i<6;i++){const yy=19+i*2.2;g.beginPath();g.moveTo(0,yy);g.bezierCurveTo(W*.3,yy+1.5,W*.6,yy-1.5,W,yy+.5);g.stroke()}for(let x=30;x<W;x+=120){g.fillStyle='rgba(30,15,5,.6)';g.beginPath();g.arc(x,24,1.8,0,7);g.fill()}g.fillStyle='rgba(0,0,0,.3)';g.fillRect(0,31,W,1.5)})}
'''.replace('SIMITSVG',SIMIT).replace('SIMIT_EXTRA',extras.simit_extra)
simit_p=[
 ("k=LV[Math.min(idx,LV.length-1)].k;const hard=idx>=LV.length;if(hard)k=7;","k=Math.min(7,3+Math.floor(idx/4)+(idx%5===4?1:0));"),
 ("  if(hard)poles.pop();\n",""),
 ("else{shake={i:best,t:.3};snd(150,.15,'sawtooth',.05);","else{shake={i:best,t:.3};snd(150,.15,'sawtooth',.05);buzz(30);"),
 ("else{shake={i:best,t:.3}}return}","else{shake={i:best,t:.3};buzz(30)}return}"),
 ("moves++;snd(420,.07,'triangle',.1,1.3);","moves++;snd(420,.07,'triangle',.1,1.3);buzz(8);"),
 ("B.done=true;B.glow=1;","B.done=true;B.glow=1;comboHit();buzz(25);"),
 ("state='stuck';texts();show('stuck',true)","state='stuck';onLose(poles.filter(p=>p.s.length&&!p.done).length);texts();show('stuck',true)"),
 ("function bgSpr(){return spr('bg'+save.lang","function bgSpr(){return spr('bg'+save.lang+save.equip"),
 ("const red=i%2===0;gr.addColorStop(0,red?'#b52a20':'#e9e4dc');gr.addColorStop(.5,red?'#e04a3a':'#ffffff');gr.addColorStop(1,red?'#b52a20':'#d8d1c6');","const red=i%2===0,A=AWN[save.equip]||AWN.kirmizi,mc=red?A[0]:A[1];gr.addColorStop(0,mix(mc,'b',.18));gr.addColorStop(.5,mix(mc,'w',.12));gr.addColorStop(1,mix(mc,'b',.18));"),
 ("  let items;\n  do{items=[];for(let i=0;i<k;i++)for(let j=0;j<CAP;j++)items.push(i);shuffle(items)}while(isTrivial(items));\n  poles=[];for(let i=0;i<k;i++)poles.push({s:items.slice(i*CAP,i*CAP+CAP).map(t=>({t,y:0,x:0,j:0})),done:false,glow:0});\n  poles.push({s:[],done:false,glow:0},{s:[],done:false,glow:0});\n","  const bigK=idx>=5?(idx>=15?2:1):0;BIGK=new Set();for(let i=0;i<bigK;i++)BIGK.add(k-1-i);\n  let thick,norm,tries=0;\n  do{const bg=[],nm=[];for(let i=0;i<k;i++)for(let j=0;j<CAP;j++)(BIGK.has(i)?bg:nm).push(i);shuffle(nm);thick=[];if(bigK){const mx=shuffle(bg.concat(nm.splice(0,CAP)));for(let i=0;i<=bigK;i++)thick.push(mx.slice(i*CAP,i*CAP+CAP))}norm=[];for(let i=0;i<nm.length;i+=CAP)norm.push(nm.slice(i,i+CAP));tries++}while(tries<60&&thick.concat(norm).some(a=>a.every(t=>t===a[0])));\n  const mk=(a,th)=>({s:a.map(t=>({t,y:0,x:0,j:0})),done:false,glow:0,thick:th});\n  poles=norm.map(a=>mk(a,false));thick.forEach((a,i)=>poles.splice(Math.min(poles.length,1+i*2),0,mk(a,true)));poles.push(mk([],false),mk([],bigK>0));\n"),
 ("function canMove(a,b){const A=poles[a],B=poles[b];if(a===b||!A.s.length||B.s.length>=CAP||A.done)return false;","function canMove(a,b){const A=poles[a],B=poles[b];if(a===b||!A.s.length||B.s.length>=CAP||A.done)return false;if(BIGK.has(A.s[A.s.length-1].t)&&!B.thick)return false;"),
 ("if(canMove(sel,best)){doMove(sel,best);sel=-1}","if(canMove(sel,best)){doMove(sel,best);sel=-1}else if(poles[sel].s.length&&BIGK.has(poles[sel].s[poles[sel].s.length-1].t)&&!poles[best].thick&&poles[best].s.length<CAP){say(save.lang==='tr'?'Büyük halka kalın sırığa!':'Big rings need a thick pole!',px[best],py[best]-CAP*RH-60);shake={i:best,t:.3};buzz(30)}"),
 ("function addPole(){if(poles.length>=10)return false;poles.push({s:[],done:false,glow:0}","function addPole(){if(poles.length>=10)return false;poles.push({s:[],done:false,glow:0,thick:true}"),
 ("function poleSpr(done){return spr('pole'+done,","function poleSpr(done,th){return spr('pole'+done+(th||0),"),
 ("gr=g.createLinearGradient(x-4,0,x+4,0);gr.addColorStop(0,done?'#b88a3a':'#8a5a2a');gr.addColorStop(.4,done?'#ffe39a':'#e0b070');gr.addColorStop(1,done?'#a8782a':'#7a4a1e');\n  rrg(g,x-4,top,8,base-top,4);g.fillStyle=gr;g.fill();","const sw=th?7.5:4;gr=g.createLinearGradient(x-sw,0,x+sw,0);gr.addColorStop(0,done?'#b88a3a':th?'#5a3418':'#8a5a2a');gr.addColorStop(.4,done?'#ffe39a':th?'#b07a45':'#e0b070');gr.addColorStop(1,done?'#a8782a':th?'#4a2a12':'#7a4a1e');\n  rrg(g,x-sw,top,sw*2,base-top,sw);g.fillStyle=gr;g.fill();if(th){for(let yy=top+14;yy<base-12;yy+=26){const bg2=g.createLinearGradient(0,yy,0,yy+4);bg2.addColorStop(0,'#fff0b0');bg2.addColorStop(1,'#b8913f');g.fillStyle=bg2;rrg(g,x-sw-1,yy,sw*2+2,4,2);g.fill()}}"),
 ("blit(poleSpr(p.done?1:0),x,y-POLE_H/2+8);","blit(poleSpr(p.done?1:0,p.thick?1:0),x,y-POLE_H/2+8);"),
 ("for(const it of p.s)drawRing(it.x-px[i]+x,it.y,KIND[it.t],p.done?1+p.glow*.15:1);","for(const it of p.s)drawRing(it.x-px[i]+x,it.y,KIND[it.t],(p.done?1+p.glow*.15:1)*(BIGK.has(it.t)?1.2:1));"),
 ("function bgSpr(){return spr('bg'+save.lang+save.equip","function bgSpr(){return spr('bg'+save.lang+save.equip+curTh.id"),
 ("ctx.fillStyle='rgba(255,255,255,.28)';for(let i=0;i<10;i++){const x=((i*53+clock*14)%(W+40))-20;ctx.fillRect(x,236+(i%4)*6,10+(i%3)*4,1.4)}","if(curTh.sea){ctx.fillStyle='rgba(255,255,255,.28)';for(let i=0;i<10;i++){const x=((i*53+clock*14)%(W+40))-20;ctx.fillRect(x,236+(i%4)*6,10+(i%3)*4,1.4)}}"),
 ("const fx=((clock*16)%(W+160))-80;blit(ferrySpr(),fx,222);","if(curTh.sea){const fx=((clock*16)%(W+160))-80;blit(ferrySpr(),fx,222)}"),
 ("  if(state!=='logo'&&state!=='menu'){rr(W/2-62,100,124,30,15);","  weather();\n  if(state!=='logo'&&state!=='menu'){rr(W/2-62,100,124,30,15);"),
 ("const tx_=px[i],ty=py[i]-14-j*RH+lift;","const tx_=px[i],ty=py[i]-21-j*RH+lift;"),
 ("for(const it of p.s)drawRing(it.x-px[i]+x,it.y,KIND[it.t],(p.done?1+p.glow*.15:1)*(BIGK.has(it.t)?1.2:1));","const sw=p.thick?7.5:4,stA=p.done?(p.thick?'#d9a850':'#f0cf80'):(p.thick?'#9a6a35':'#d6a060'),stB=p.done?(p.thick?'#a8782a':'#b88a3a'):(p.thick?'#4a2a12':'#7a4a1e');for(const it of p.s){const sc=(p.done?1+p.glow*.15:1)*(BIGK.has(it.t)?1.2:1),rx=it.x-px[i]+x;drawRing(rx,it.y,KIND[it.t],sc);if(Math.abs(it.x-px[i])<3){const s2=sc*1.16,hy=it.y+1-3.5*s2;ctx.save();ctx.beginPath();ctx.ellipse(rx,hy,7.6*s2,3.5*s2,0,0,7);ctx.clip();const sg=ctx.createLinearGradient(x-sw,0,x+sw,0);sg.addColorStop(0,stB);sg.addColorStop(.4,stA);sg.addColorStop(1,stB);ctx.fillStyle=sg;ctx.fillRect(x-sw,hy-5*s2,sw*2,10*s2);const sh=ctx.createLinearGradient(0,hy-3.5*s2,0,hy+3.5*s2);sh.addColorStop(0,'rgba(20,8,0,.15)');sh.addColorStop(.55,'rgba(20,8,0,0)');sh.addColorStop(1,'rgba(20,8,0,.55)');ctx.fillStyle=sh;ctx.fillRect(rx-9*s2,hy-3.5*s2,18*s2,7*s2);ctx.restore()}}"),
 ("gr=g.createLinearGradient(0,base-8,0,base+8);gr.addColorStop(0,'#8a5a32');gr.addColorStop(1,'#4a2a12');rrg(g,x-25,base-7,50,14,6);g.fillStyle=gr;g.fill();","gr=g.createLinearGradient(0,base-2,0,base+9);gr.addColorStop(0,'#6a3e1c');gr.addColorStop(1,'#3a200c');g.fillStyle=gr;g.beginPath();g.ellipse(x,base+3,27,9,0,0,7);g.fill();gr=g.createRadialGradient(x-6,base-3,2,x,base,28);gr.addColorStop(0,'#d09a62');gr.addColorStop(1,'#8a5a32');g.fillStyle=gr;g.beginPath();g.ellipse(x,base-1,27,8.5,0,0,7);g.fill();g.strokeStyle='rgba(60,30,10,.35)';g.lineWidth=1;g.beginPath();g.ellipse(x,base-1,19,5.8,0,0,7);g.stroke();g.fillStyle='rgba(0,0,0,.35)';g.beginPath();g.ellipse(x,base-1,9,3,0,0,7);g.fill();"),
 ("g.fillStyle='rgba(255,255,255,.22)';rrg(g,x-23,base-6,46,2.5,1.2);g.fill();","g.strokeStyle='rgba(255,230,190,.35)';g.lineWidth=1.2;g.beginPath();g.ellipse(x,base-1.4,26,8,0,Math.PI*1.05,Math.PI*1.95);g.stroke();"),
 ("  poles.forEach((_,i)=>drawPole(i));","  [...new Set(py)].forEach(y=>ctx.drawImage(shelfSpr(),0,y-8,W,52));\n  poles.forEach((_,i)=>drawPole(i));"),
 ("it.y=py[i]-14-j*RH-200","it.y=py[i]-21-j*RH-200"),

]
SKY_NEW="  const T=curTh;let gr=g.createLinearGradient(0,40,0,232);gr.addColorStop(0,T.sky[0]);gr.addColorStop(.6,T.sky[1]);gr.addColorStop(1,T.sky[2]);g.fillStyle=gr;g.fillRect(0,0,W,240);\n  gr=g.createRadialGradient(T.sun[0],T.sun[1],4,T.sun[0],T.sun[1],95);gr.addColorStop(0,T.sun[2]);gr.addColorStop(.15,T.sun[3]);gr.addColorStop(1,'rgba(255,230,160,0)');g.fillStyle=gr;g.fillRect(T.sun[0]-100,T.sun[1]-100,200,200);\n  for(let k=0;k<7;k++){g.save();g.translate(T.sun[0],T.sun[1]);g.rotate(Math.PI*.5+(k-3)*.22);const rg=g.createLinearGradient(0,0,300,0);rg.addColorStop(0,T.sun[3]);rg.addColorStop(1,'rgba(255,255,255,0)');g.globalAlpha=.16;g.fillStyle=rg;g.beginPath();g.moveTo(0,0);g.lineTo(300,-16-k%2*8);g.lineTo(300,16+k%2*8);g.fill();g.restore()}\n  for(const[x,y,s]of[[70,118,1],[250,104,.8],[160,140,.6]]){for(const[a,b,r]of[[0,0,18],[20,-8,22],[42,0,16],[22,6,16]]){gr=g.createRadialGradient(x+a*s,y+b*s-4,2,x+a*s,y+b*s,r*s);gr.addColorStop(0,'rgba(255,255,255,'+T.cl+')');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.beginPath();g.arc(x+a*s,y+b*s,r*s,0,7);g.fill()}}\n  g.fillStyle=T.far;g.beginPath();g.moveTo(0,206);for(let x=0;x<=W;x+=20)g.lineTo(x,198+Math.sin(x*.05)*5+Math.sin(x*.13)*3);g.lineTo(W,232);g.lineTo(0,232);g.fill();\n  skyline(g,T.sk,0,160,400,66,T.sil,T.acc);\n  if(T.sea){gr=g.createLinearGradient(0,226,0,262);gr.addColorStop(0,T.sea[0]);gr.addColorStop(1,T.sea[1]);g.fillStyle=gr;g.fillRect(0,226,W,36);g.fillStyle='rgba(255,240,200,.35)';for(let i=0;i<22;i++)g.fillRect(T.sun[0]-45+Math.random()*90,230+Math.random()*28,4+Math.random()*10,1.4)}\n  else{gr=g.createLinearGradient(0,226,0,262);gr.addColorStop(0,T.ground[0]);gr.addColorStop(1,T.ground[1]);g.fillStyle=gr;g.fillRect(0,226,W,36);for(let i=0;i<16;i++){g.fillStyle='rgba(0,0,0,.12)';g.beginPath();g.ellipse(Math.random()*W,236+Math.random()*22,10+Math.random()*12,3,0,0,7);g.fill()}}\n"

sv=open('/home/claude/simitci/v3.html').read()
_a0=sv.index("  let gr=g.createLinearGradient(0,40,0,232);")
_a1=sv.index("  gr=g.createLinearGradient(0,262,0,H);gr.addColorStop(0,'#9a6a3e');gr.addColorStop(1,'#6e4524');")
simit_p.append((sv[_a0:_a1],SKY_NEW))
simit_p+=[
 ("const RH=24;","const RH=20;"),
 ("function gen(idx){","function genOld(idx){"),
 ("function canMove(a,b){","function canMoveOld(a,b){"),
 ("function drawPole(i){","function drawPoleOld(i){"),
 ("function poleSpr(done,th){","function poleSprOld(done,th){"),
 ("function poleGlow(){","function poleGlowOld(){"),
 ("const tx_=px[i],ty=py[i]-21-j*RH+lift;","const tx_=px[i],ty=py[i]-22-j*RH+lift;"),
 ("it.y=py[i]-21-j*RH-200","it.y=py[i]-22-j*RH-200"),
 ("p.s.forEach((it,j)=>{const lift=","p.s.forEach((it,j)=>{if(it.land>0)it.land-=dt;const lift="),
 ("}else{it.arc=0;","}else{if(it.arc){it.land=.22;landFx(it)}it.arc=0;"),
 ("else if(poles[sel].s.length&&BIGK.has(poles[sel].s[poles[sel].s.length-1].t)&&!poles[best].thick&&poles[best].s.length<CAP){say(save.lang==='tr'?'Büyük halka kalın sırığa!':'Big rings need a thick pole!',px[best],py[best]-CAP*RH-60);shake={i:best,t:.3};buzz(30)}","else if(ruleMsg(sel,best)){shake={i:best,t:.3};buzz(30)}"),
 ("  poles.forEach((_,i)=>drawPole(i));","  poles.forEach((_,i)=>drawPole(i));\n  steam();"),
 ("function drawBg(){\n  ctx.drawImage(bgSpr(),0,0,W,H);","function drawBg(){\n  ctx.drawImage(bgSpr(),0,0,W,H);clouds();"),
 ("DPR=Math.min(devicePixelRatio||1,2.5)","DPR=Math.min(devicePixelRatio||1,3)"),
 ("gr=g.createLinearGradient(0,50,0,60);gr.addColorStop(0,'#5a3418');gr.addColorStop(1,'#8a5a30');g.fillStyle=gr;g.fillRect(0,52,W,6);","gr=g.createLinearGradient(0,50,0,60);gr.addColorStop(0,'#5a3418');gr.addColorStop(1,'#8a5a30');g.fillStyle=gr;g.fillRect(0,52,W,6);for(let i=0;i<10;i++){const fx=i*40+20;g.strokeStyle='rgba(0,0,0,.13)';g.lineWidth=1.2;g.beginPath();g.moveTo(i*40+9,58);g.quadraticCurveTo(i*40+11,72,i*40+12,84);g.moveTo(i*40+31,58);g.quadraticCurveTo(i*40+29,72,i*40+28,84);g.stroke();g.fillStyle='#e8c25a';g.beginPath();g.moveTo(fx-3,89);g.lineTo(fx+3,89);g.lineTo(fx+1.6,99);g.lineTo(fx-1.6,99);g.fill();g.fillStyle='#b8913f';g.beginPath();g.arc(fx,89,2.6,0,7);g.fill()}gr=g.createLinearGradient(0,92,0,142);gr.addColorStop(0,'rgba(0,0,0,.24)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(0,92,W,50);"),
]
simit_p+=[ ("for(let i=0;i<n;i++){const it=A.s.pop();B.s.push(it);it.arc=1}","for(let i=0;i<n;i++){const it=A.s.pop();B.s.push(it);it.arc=1}revealTops();"),
 ("p.s.forEach((it,j)=>{if(it.land>0)it.land-=dt;","p.s.forEach((it,j)=>{if(it.land>0)it.land-=dt;if(it.rv>0)it.rv-=dt;"),
]
simit_p+=[ ("if(state==='play'&&!anyMove()){state='stuck';","if(state==='play'&&!anyMove()){if(kidRescue())return;state='stuck';"),
 ("const n=poles.length,rows=n>6?2:1,per=Math.ceil(n/rows);","const n=poles.length,rows=n>6?2:1,per=Math.ceil(n/rows);RSC=per>5?.98:1.28;"),
 ("if(poles.length>=10)return false","if(poles.length>=12)return false"),
]
simit_p+=[("  for(let y=262;y<H;y+=36){","  simBack(g,T);if(0)for(let y=262;y<H;y+=36){"),
 ("function bgSpr(){return spr('bg'+save.lang+save.equip+curTh.id","function bgSpr(){return spr('bg'+save.lang+save.equip+curTh.id+py.join('_')")]
simit_p.append(("  gr=g.createLinearGradient(0,262,0,H);gr.addColorStop(0,'#9a6a3e');gr.addColorStop(1,'#6e4524');","  gr=g.createLinearGradient(0,262,0,H);gr.addColorStop(0,T.wood[0]);gr.addColorStop(1,T.wood[1]);"))
build('/home/claude/simitci/v3.html','/home/claude/simitci/index.html',
 '--a1:#ffcb78;--a:#f3b14e;--a2:#dc9426;--ash:#a0600e;--atx:#2a1500;--m1:#16304a;--m2:#0b1a2a;--c1:#1c3550;--c2:#0a1522',simit_glue,simit_p)
print('simit ok')
