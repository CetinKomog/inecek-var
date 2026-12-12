INECEK=r'''

G.remap=1;
G.sub2=[['Beşiktaş\'ta akşam trafiği','Evening traffic in Beşiktaş'],['Ulus\'ta gece seferi','Night run in Ulus'],['Karşıyaka\'da bayram','Holiday in Karşıyaka'],['Lara\'da gece','Night in Lara'],['Uzungöl yolunda sis','Fog on the Uzungöl road'],['Ürgüp\'te şafak','Dawn in Ürgüp']];
G.feat={0:{tr:['Nasıl oynanır?','Dolmuşa dokun. Aynı renk yolcular biner.'],en:['How to play','Tap a dolmuş. Same-colour passengers hop on.']},
 5:{tr:['Bavullu yolcu!','Bavullu yolcu sadece büyük midibüse biner.'],en:['Luggage!','Passengers with luggage only ride the big midibus.']},
 10:{tr:['Teyzeler geliyor!','Teyzeler yavaş biner. Biraz sabır!'],en:['Aunties!','Aunties board slowly. Be patient!']},
 13:{tr:['Öğrenciler!','Okul çantalı öğrenci sadece belediye otobüsüne biner.'],en:['Students!','Students with school bags only ride the city bus.']}};
{const P=(col,type)=>personSpr({col,type,skin:1}),Bs=(col,cap)=>busSpr(col,cap),mk=(it,gc,gcap,bc,bcap)=>()=>({ty:100,slot:[0,-4],mh:66,
  item:(g,x,y)=>bl(g,it,x,y,1.7),good:(g,x,y)=>bl(g,Bs(gc,gcap),x,y,.86),bad:(g,x,y)=>bl(g,Bs(bc,bcap),x,y,.86)});
 G.demos={0:()=>mk(P(0,'x'),0,4,2,4)(),5:()=>mk(P(1,'bavul'),1,6,1,4)(),13:()=>mk(P(3,'okul'),3,8,3,4)()}}
G.seedOff=[0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,2,0,0,0,0,0,1,1,0,0,0,0,1,0,0,1,0,0,1,1,0,0,0,1,0,2,0,0,0,1,0,0,0,0,0,0,2,0,1,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,1,1,0,1,0,1,0,0,0,0,0,6,2,1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,2,1,0,0,2,0,0,2,0];
G.aud={id:'all',cb:1,hint:12,stats:1,daily:{tr:'Günün Seferi',en:'Daily Route'}};
{const _lv=lvCfg;lvCfg=function(i){const L=_lv(Dh(i)),Gt=_lv(Dm(i));for(const k in Gt)if(typeof Gt[k]==='boolean')L[k]=Gt[k];if(EASE){L.mix=Math.max(1,L.mix-EASE);if(EASE>1)L.per=Math.max(3,L.per-1)}return L}}
{const _db=drawBus;drawBus=function(b,g){if(b.rot&&Math.abs(b.rot)>.005){_db(b,g);return}_db(b,g);if(save.set.cb)cbSym(ctx,b.x,b.y-busH(b.cap)/2+17,b.col,6.5)}}
{const _dp=drawPerson;drawPerson=function(x,y,p,s=1){_dp(x,y,p,s);if(save.set.cb)cbSym(ctx,x,y+6*s,p.col,3.8*s)}}
G.hint=()=>{if(!bays.includes(null))return null;const busy=bays.filter(b=>b&&b.load<b.cap);
  for(const q of queue.slice(0,14)){if(busy.some(b=>b.col===q.col&&vcls(b.cap)===(q.cls||0)))continue;
    for(let l=0;l<lanes.length;l++){const b=lanes[l][0];if(b&&b.col===q.col&&vcls(b.cap)===(q.cls||0))return{a:{x:b.x,y:b.y}}}}return null};
'''
CAY=r'''

G.remap=1;G.curve=.62;G.dmax=26;
G.sub2=[['Çay bahçesinde hasat','Harvest in the tea garden'],['Sümela yolunda mola','A break on the Sümela road'],['Gece mesaisi çayı','Night-shift tea'],['Lale bahçesinde akşam','Evening in the tulip garden'],['Kızlarağası Hanı','Kızlarağası Inn'],['Limanda gece çayı','Night tea at the harbour']];
G.feat={0:{tr:['Nasıl oynanır?','Demliğe dokun. Aynı renk bardakları doldurur.'],en:['How to play','Tap a teapot. It fills glasses of its colour.']},
 5:{tr:['Duble bardak!','Kulplu duble sadece semaverden dolar.'],en:['Double mugs!','Handled double mugs only fill from a samovar.']},
 8:{tr:['Yeni çay: Kuşburnu!','Pembe kuşburnu menüde.'],en:['New tea: Rosehip!','Pink rosehip joins the menu.']},
 12:{tr:['Yeni çay: Hibisküs!','Mor hibisküs menüde.'],en:['New tea: Hibiscus!','Purple hibiscus joins the menu.']},
 13:{tr:['Türk kahvesi!','Kahve fincanı sadece bakır cezveden dolar.'],en:['Turkish coffee!','Coffee cups only fill from the copper cezve.']}};
{const gs=(f,ci,full)=>{const c=f(ci,full);return c},S=c=>62/c.w,mk=(pot,good,goodF,bad)=>()=>({ty:118,slot:[0,-60],mh:50,
  item:(g,x,y)=>bl(g,pot,x,y,1.05),good:(g,x,y,done)=>{const c=done?goodF:good;bl(g,c,x,y,S(c))},bad:(g,x,y)=>bl(g,bad,x,y,S(bad))});
 G.demos={0:()=>mk(potSpr(0),glassSpr(0,0),glassSpr(0,1),glassSpr(2,0))(),5:()=>mk(semSpr(1),dubleSpr(1,0),dubleSpr(1,1),glassSpr(1,0))(),13:()=>mk(cezveSpr(4),fincanSpr(4,0),fincanSpr(4,1),glassSpr(4,0))()}}
G.hint=()=>{if(belt.length>=MAXBELT||movers.length)return null;const T=[];for(let sd=0;sd<4;sd++)for(let i=0;i<N;i++){const g=targetFor(sd,i);if(g)T.push(g)}
  let best=null,bs=0;cols.forEach(cl=>{const p=cl[0];if(!p)return;const sc=T.filter(g=>g.col===p.col).length;if(sc>bs){bs=sc;best=p}});
  tray.forEach(p=>{if(!p)return;const sc=T.filter(g=>g.col===p.col).length;if(sc>bs){bs=sc;best=p}});return best?{a:{x:best.x,y:best.y}}:null};
G.seedOff=[0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,0,0,0,0,0,0,1,0,0,1,0,0,0,2,1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,2,0,0,0];
G.aud={id:'adult',adult:1,cb:1,stats:1,daily:{tr:'Günün Demi',en:'Daily Brew'}};
{const _lv=lvCfg;lvCfg=function(i){const L=_lv(Dh(i)),Gt=_lv(Dm(i));for(const k in Gt)if(typeof Gt[k]==='boolean')L[k]=Gt[k];L.nc=Gt.nc;if(EASE)L.tray=Math.min(6,L.tray+EASE);return L}}
{const _dg=drawGlass;drawGlass=function(c){_dg(c);if(save.set.cb&&c.st!=='gone')cbSym(ctx,cellX(c),cellY(c)+3,c.col,4.6)}}
{const _dpt=drawPot;drawPot=function(p,g){_dpt(p,g);if(save.set.cb)cbSym(ctx,p.x,p.y-7,p.col,5.2)}}
'''
SIMIT=r'''

G.feat={0:{tr:['Nasıl oynanır?','Aynı simitleri aynı sırığa topla!'],en:['How to play','Stack matching simits on the same pole!']},
 20:{tr:['Gizli simit!','Üstündekini kaldır, altından ne çıkacak gör!'],en:['Hidden simit!','Lift the one on top to see what is underneath!']},
 30:{tr:['Büyük simit!','Büyük simit sadece kalın sırığa takılır.'],en:['Big simit!','Big simits only fit the thick pole.']},
 45:{tr:['Minik simit!','Minik simit sadece ince şişe takılır.'],en:['Tiny simit!','Tiny simits only fit the thin skewer.']}};
G.sub2=[['Galata\'da akşam','Evening in Galata'],['Kale\'de karlı sabah','Snowy morning at the Castle'],['Alsancak\'ta bayram','Holiday in Alsancak'],['Cumalıkızık sabahı','Morning in Cumalıkızık'],['Boztepe\'de gün batımı','Sunset on Boztepe'],['Liman\'da gece','Night at the harbour']];
{const PS=.84,base=(g,x,y,ty,rings,sc=1)=>{bl(g,poleSpr(0,ty),x,y-(POLE_H/2-8)*PS,PS);rings.forEach((t,j)=>bl(g,ringSpr(t),x,y-(22+j*RH)*PS,PS*1.16*sc))},
  rs=(t,s)=>(g,x,y)=>bl(g,ringSpr(t),x,y,PS*1.16*s),
  mk=(t,s,gty,gr,bty,br)=>()=>({ty:180,ay:198,slot:[0,-(22+gr.length*RH)*PS],mh:128,item:rs(t,s),good:(g,x,y)=>base(g,x,y,gty,gr,s),bad:(g,x,y)=>base(g,x,y,bty,br,s)});
 G.demos={0:mk(0,1,0,[0,0],0,[7,7]),30:mk(3,1.25,1,[],0,[]),45:mk(9,.62,2,[],0,[]),
  20:()=>({custom:(g,T)=>{const X=100,Y=184,X2=210;base(g,X2,Y,0,[]);
    const k=T<.6?0:Math.min(1,(T-.6)/.8),top=dArc({x:X,y:Y-(22+RH)*PS},{x:X2,y:Y-22*PS},dEase(k),40);
    bl(g,poleSpr(0,0),X,Y-(POLE_H/2-8)*PS,PS);
    const fk=T<1.5?0:Math.min(1,(T-1.5)/.6),sy=Math.abs(Math.cos(fk*Math.PI)),real=fk>.5;
    g.save();g.translate(X,Y-22*PS);g.scale(1,Math.max(.08,sy));bl(g,ringSpr(real?10:MYS),0,0,PS*1.16);g.restore();
    if(!real){g.save();g.translate(X,Y-22*PS+9);g.beginPath();g.arc(0,0,9,0,7);g.fillStyle='#d63a2f';g.fill();g.fillStyle='#fff';g.font='800 13px sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('?',0,1);g.restore()}
    bl(g,ringSpr(0),top.x,top.y,PS*1.16);
    if(T<.6)dTap(g,X,Y-80,T/.6);if(T>2.1)dSpark(g,X,Y-22*PS,Math.min(1,(T-2.1)/.8))}})}}
G.seedOff=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,2,0,0,1,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,0,1,0,1,2,0,0,0,1,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,2,1,2,0,1,0,0,1,2,0,0,0,0,3,3,0,0,0,2,0,1,1,0,0,0,0,0,0,0,0,2,0,1,1,3,0,0,1,0,2,0,2,0];
G.aud={id:'kid',kid:1,hint:6,brk:1,gate:1,album:1,noLose:1};G.adcfg={inter:true,interFrom:10,interEvery:4,interGapS:150};
G.hint=()=>{const n=poles.length,t0=performance.now(),pt=(a,b)=>({a:{x:px[a],y:py[a]-34},b:{x:px[b],y:py[b]-34}});
  const base=poles.map(p=>({s:p.s.map(i=>({t:i.t})),thick:p.thick,sis:p.sis})),c=[];
  for(let a=0;a<n;a++)for(let b=0;b<n;b++){if(!canMove(a,b))continue;const A=poles[a];if(!poles[b].s.length&&topRun(A)===A.s.length)continue;c.push([a,b,poles[b].s.length?0:1])}
  c.sort((x,y)=>x[2]-y[2]);
  for(const [a,b] of c){if(performance.now()-t0>140)break;const m=Math.min(topRun(poles[a]),CAP-poles[b].s.length),P=base.map(p=>({s:p.s.slice(),thick:p.thick,sis:p.sis}));P[b].s.push(...P[a].s.splice(P[a].s.length-m,m));if(solvable(P,1800))return pt(a,b)}
  return c.length?pt(c[0][0],c[0][1]):null};
'''
CSS=r'''
#hand{position:fixed;z-index:30;width:58px;height:58px;margin:-6px 0 0 -18px;pointer-events:none;transition:left .55s cubic-bezier(.5,0,.3,1),top .55s cubic-bezier(.5,0,.3,1);filter:drop-shadow(0 6px 10px #0008)}
#hand svg{width:100%;height:100%;animation:hTap .95s ease-in-out infinite;transform-origin:40% 20%}
@keyframes hTap{0%,100%{transform:translateY(8px) scale(1)}45%{transform:translateY(-4px) scale(1.06)}60%{transform:translateY(6px) scale(.92)}}
.setR{display:flex;justify-content:space-between;align-items:center;width:100%;min-height:48px;padding:0 14px;border:0;border-radius:14px;background:#ffffff14;color:#fff;font:700 16px inherit;font-family:inherit;cursor:pointer}
.setR b{color:var(--a);font-size:15px}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;width:100%;margin-top:6px}
.stats h3{grid-column:1/-1;margin:4px 0 0;font-size:15px;color:#fffa;text-align:left}
.stats div{background:#0003;border-radius:12px;padding:8px 2px;display:grid}
.stats b{font-size:22px;color:#fff}.stats small{font-size:11px;color:#fffa;font-weight:700}
.pad{display:grid;grid-template-columns:repeat(3,64px);gap:8px;justify-content:center}
.pad button{height:58px;border:0;border-radius:16px;background:#ffffff1c;color:#fff;font:800 26px inherit;font-family:inherit;cursor:pointer}
.pad button.ok{background:var(--a);color:var(--atx)}
#gMsg{min-height:18px;font-size:14px;color:#ff8c84}
.album{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;width:100%;max-height:52vh;overflow:auto}
.album canvas{width:100%!important;max-width:64px;height:auto!important}.album div{display:grid;justify-items:center;background:#0003;border-radius:12px;padding:4px 2px}
.album small{font-size:10px;font-weight:700;color:#fffc;line-height:1.1;text-align:center}
.nk canvas{width:120px!important;height:120px!important;animation:pop .6s cubic-bezier(.3,1.6,.5,1)}
.demo{width:300px;height:214px;max-width:100%;display:block;margin:0 auto -6px}
.brkArt{font-size:64px;line-height:1}
.dRes{display:grid;justify-items:center;font-size:34px;color:var(--a);letter-spacing:4px}.dRes small{font-size:14px;color:#fffc;letter-spacing:0}
#dBtn.ready::after{content:'';position:absolute;top:4px;right:6px;width:10px;height:10px;border-radius:50%;background:#e8423b;box-shadow:0 0 0 2px #fff}
body.big .btn{font-size:1.18em;min-height:60px}
body.big #popText,body.big #wSub,body.big #wHood,body.big .card p{font-size:18px!important;line-height:1.35}
body.big .side b,body.big .side small{font-size:13px}
body.big #lvl,body.big .pill{font-size:1.12em}
body.big #toast{font-size:18px}
.aud-kid .btn{min-height:62px;font-size:22px;border-radius:22px}
.aud-kid #bLang,.aud-kid #bVib,.aud-kid #bMus{display:none}
.aud-kid .side{width:72px}
#hud{height:auto!important;top:8px!important;padding:0 8px!important;gap:6px!important;font-size:var(--hf,16px)!important;align-items:center}
#hud .pill{flex:0 0 auto;height:2.55em;min-width:2.55em;padding:0 .8em;font-size:1em!important;border-radius:1.3em;gap:.4em;line-height:1;justify-content:center}
#hud #home,#hud #mute,#hud #undo{width:2.55em;padding:0}
#hud .sp{flex:1 1 0!important;min-width:0}
#hud .coin{width:1.1em;height:1.1em;flex:0 0 auto}
#hud #lvl{letter-spacing:.01em}
.aud-kid #hud{--hf:17.5px}
'''
SFXP={'inecek-var':[("ctx=cv.getContext('2d')","ctx=cv.getContext('2d',{alpha:false})"),("snd(140,.18,'sawtooth',.06)","SFX.err();JU.shake(5)"),("snd(620,.07,'triangle',.12,1.4)","SFX.tap();SFX.whoosh()"),("snd(480+f.b.filled*70,.06,'triangle',.11)","SFX.place()"),("snd(220,.5,'sawtooth',.07,.5)","SFX.lose()"),("snd(700,.1,'triangle',.1,1.5)","SFX.power()")],
 'cay-ocagi':[("ctx=cv.getContext('2d')","ctx=cv.getContext('2d',{alpha:false})"),("snd(140,.16,'sawtooth',.05)","SFX.err();JU.shake(5)"),("snd(520,.08,'triangle',.1,1.5)","SFX.tap();SFX.whoosh()"),("snd(300+Math.random()*80,.12,'triangle',.05,1.6)","SFX.pour()"),("snd(220,.5,'sawtooth',.07,.5)","SFX.lose()"),("snd(700,.1,'triangle',.1,1.5)","SFX.power()")],
 'simitci':[("ctx=cv.getContext('2d')","ctx=cv.getContext('2d',{alpha:false})"),("moves++;snd(420,.07,'triangle',.1,1.3)","moves++;SFX.place()"),("[660,880,1100].forEach((f,i)=>snd(f,.12,'triangle',.1,0,i*.07));",""),("snd(300,.08,'sine',.08,.7)","SFX.undo()"),("snd(600,.05,'sine',.08)","SFX.pick()"),("shake={i:best,t:.3};snd(150,.15,'sawtooth',.05)","shake={i:best,t:.3};SFX.err()"),("snd(700,.1,'triangle',.1,1.5)","SFX.power()")]}
CSS+=r'''
.btn,.side,.setR,.pad button{transition:transform .09s cubic-bezier(.3,1.6,.5,1),filter .09s}
.btn:active,.side:active,.setR:active,.pad button:active{transform:scale(.93);filter:brightness(1.12)}
#cv{will-change:transform}
'''
CSS+=r'''
#adMock{position:fixed;inset:0;z-index:60;background:#000d;display:grid;place-items:center}
#adMock.hide{display:none}
.adBox{width:78%;max-width:320px;background:#1d222b;border-radius:18px;padding:22px 18px;display:grid;gap:12px;text-align:center;color:#fff;position:relative}
.adBox b{font-size:15px}.adBox small{color:#fffa;min-height:16px}
.adBar{height:8px;border-radius:4px;background:#ffffff1f;overflow:hidden}.adBar i{display:block;height:100%;width:0;background:var(--a)}
#adClose{position:absolute;top:8px;right:8px;width:34px;height:34px;border-radius:50%;border:0;background:#fff;color:#111;font-size:16px;font-weight:800}
#bX2{margin-bottom:2px}
'''
CSS+=r'''
#lvl{white-space:nowrap}
'''
