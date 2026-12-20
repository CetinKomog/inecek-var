def mini_bus(extra,body='#f5c518',stripe='#1c4f97'):
    return ('<svg viewBox="0 0 86 64"><ellipse cx="43" cy="56" rx="34" ry="4" fill="#000" opacity=".35"/>'
     f'<path d="M10 22 Q10 16 16 16 H64 Q70 16 73 22 L79 34 Q80 37 80 40 V48 Q80 51 77 51 H11 Q8 51 8 48 V25 Q8 22 10 22Z" fill="{body}"/>'
     f'<rect x="8" y="40" width="72" height="3" fill="{stripe}"/>'
     '<g fill="#24384f"><rect x="13" y="21" width="12" height="11" rx="2"/><rect x="28" y="21" width="12" height="11" rx="2"/><rect x="43" y="21" width="12" height="11" rx="2"/></g><path d="M60 21 H66 Q68 21 70 24 L75 33 H60Z" fill="#24384f"/>'
     '<circle cx="22" cy="51" r="6" fill="#1a1d23"/><circle cx="22" cy="51" r="2.6" fill="#9aa3ad"/><circle cx="66" cy="51" r="6" fill="#1a1d23"/><circle cx="66" cy="51" r="2.6" fill="#9aa3ad"/>'
     +extra+'</svg>')
NAZAR='<circle cx="68" cy="28" r="3" fill="#1e5fd0"/><circle cx="68" cy="28" r="1.8" fill="#fff"/><circle cx="68" cy="28" r=".9" fill="#000"/>'
PUSKUL=''.join(f'<path d="M{61+i*2.6} 21 l1 5 l-2 0z" fill="{["#e8423b","#f5c518","#2fb36b"][i%3]}"/>' for i in range(5))
BAYRAK='<line x1="20" y1="16" x2="20" y2="4" stroke="#ccc" stroke-width="1.5"/><rect x="20" y="4" width="14" height="9" fill="#e30a17"/><circle cx="25.5" cy="8.5" r="2.8" fill="#fff"/><circle cx="26.4" cy="8.5" r="2.3" fill="#e30a17"/><path d="M29.6 8.5 l-1.6 .5 1-1.3 v1.6 l-1-1.3z" fill="#fff"/>'
CICEK=''.join(f'<g transform="translate({x} 36)"><circle r="2.2" cx="0" cy="-2.2" fill="#ff7ab0"/><circle r="2.2" cx="2.2" cy="0" fill="#ff7ab0"/><circle r="2.2" cx="0" cy="2.2" fill="#ff7ab0"/><circle r="2.2" cx="-2.2" cy="0" fill="#ff7ab0"/><circle r="1.4" fill="#ffd84a"/></g>' for x in (18,34,50))
KROM='<rect x="8" y="44" width="72" height="3" fill="#e6ebf0"/><rect x="77" y="38" width="4" height="10" rx="1" fill="#cfd6de"/><rect x="7" y="38" width="4" height="10" rx="1" fill="#cfd6de"/><circle cx="22" cy="51" r="3.4" fill="#e6ebf0"/><circle cx="66" cy="51" r="3.4" fill="#e6ebf0"/>'
inecek_extra='''
Object.assign(G,{
 comboWin:3.5,combo:{tr:['Süper!','Harika!','Kaptan!','Bas gaza!','Efsane şoför!'],en:['Super!','Great!','Captain!','Full throttle!','Legend!']},
 nearMax:12,near:{tr:n=>'Sadece '+n+' yolcu kalmıştı!',en:n=>'Only '+n+' passengers were left!'},
 goal:{tr:'Duraktaki bütün yolcuları dolmuşlara bindir.',en:'Get every passenger at the stop onto a minibus.'},
 boost:{price:120,tr:['Ek peronla başla','Bölüme 4. peron açık başlar.'],en:['Start with an extra bay','You begin with a 4th bay open.'],icon:'<svg viewBox="0 0 40 40"><rect x="2" y="8" width="36" height="26" rx="6" fill="#2c313b"/><path d="M11 8v26M20 8v26M29 8v26" stroke="#fff" stroke-width="2"/><rect x="30" y="12" width="7" height="18" rx="2" fill="#2fb36b"/><path d="M33.5 16v10M28.5 21h10" stroke="#fff" stroke-width="2.4"/></svg>',apply:()=>freeBay()},
 streakBonus:()=>freeBay(),streakLbl:{tr:'bedava ek peron',en:'free extra bay'},
 event:{tr:['Bayram Trafiği','Bayram öncesi otogar kaynıyor! 5 durakta yolcuları yetiştir, özel Altın Dolmuş süsünü kazan.'],en:['Holiday Rush','The bus terminal is packed before the holiday! Clear 5 stops to win the exclusive Golden Dolmuş style.']},
 shop:[
  {id:'klasik',tr:'Klasik nazarlı',en:'Classic evil eye',price:0,svg:'%s'},
  {id:'puskul',tr:'Püsküllü',en:'Tassels',price:250,svg:'%s'},
  {id:'bayrak',tr:'Ay yıldızlı',en:'Crescent flag',price:400,svg:'%s'},
  {id:'cicek',tr:'Çiçekli',en:'Flower power',price:600,svg:'%s'},
  {id:'krom',tr:'Krom jantlı',en:'Chrome trim',price:900,svg:'%s'},
  {id:'altin',tr:'Altın Dolmuş',en:'Golden Dolmuş',price:0,ev:true,svg:'%s'}]
});
function freeBay(){if(bays.length<6)bays.push(null)}
''' % (mini_bus(NAZAR),mini_bus(NAZAR+PUSKUL),mini_bus(NAZAR+BAYRAK),mini_bus(NAZAR+CICEK),mini_bus(NAZAR+KROM),mini_bus(NAZAR+'<path d="M12 18 H64" stroke="#fff6c8" stroke-width="2" opacity=".7"/>',body='#e6b422',stripe='#7a5a00'))
# accessory drawing inside the top-down bus sprite (g, cx, t, b, bh available)
inecek_acc=r'''
  const eq=save.equip;
  if(eq==='puskul'){const cs_=['#e8423b','#f5c518','#2fb36b','#2f7de1'];for(let i=0;i<7;i++){g.fillStyle=cs_[i%4];g.beginPath();g.moveTo(cx-15+i*5,b-19);g.lineTo(cx-13.2+i*5,b-12.5);g.lineTo(cx-16.8+i*5,b-12.5);g.fill()}g.fillStyle='#f5c518';g.fillRect(cx-17,b-20,34,1.6)}
  if(eq==='bayrak'){g.fillStyle='#e30a17';rrg(g,cx+5,t+3,13,8.5,1);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(cx+10,t+7.2,2.6,0,7);g.fill();g.fillStyle='#e30a17';g.beginPath();g.arc(cx+10.8,t+7.2,2.1,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(cx+13.6,t+7.2,1,0,7);g.fill()}
  if(eq==='cicek'){for(const[x,y]of[[cx-20.5,t+bh*.3],[cx+20.5,t+bh*.55],[cx-20.5,t+bh*.72]]){g.fillStyle='#ff7ab0';for(let a=0;a<5;a++){g.beginPath();g.arc(x+Math.cos(a*1.257)*2.2,y+Math.sin(a*1.257)*2.2,1.8,0,7);g.fill()}g.fillStyle='#ffd84a';g.beginPath();g.arc(x,y,1.3,0,7);g.fill()}}
  if(eq==='krom'||eq==='altin'){const m=eq==='altin'?['#fff3b0','#e6b422','#8a6a00']:['#ffffff','#c9d1da','#6d7782'];const gg=g.createLinearGradient(cx-24,0,cx+24,0);gg.addColorStop(0,m[2]);gg.addColorStop(.5,m[0]);gg.addColorStop(1,m[2]);g.strokeStyle=gg;g.lineWidth=2.2;rrg(g,cx-24,t,48,bh,13);g.stroke();g.fillStyle=m[1];rrg(g,cx-20,b-2,40,3,1.5);g.fill();rrg(g,cx-18,t-1,36,3,1.5);g.fill();if(eq==='altin'){g.strokeStyle=m[1];g.lineWidth=1.2;rrg(g,cx-15,t+17,30,10,3);g.stroke();g.fillStyle='rgba(255,230,140,.25)';rrg(g,cx-17,t+14,34,bh-37,8);g.fill()}}
'''
# ---- çay
def mini_glass(rim,extra=''):
    return ('<svg viewBox="0 0 86 64"><ellipse cx="43" cy="57" rx="26" ry="5" fill="#000" opacity=".3"/><ellipse cx="43" cy="53" rx="26" ry="6.5" fill="#c8332f"/>'
     f'<ellipse cx="43" cy="53" rx="20" ry="4.5" fill="none" stroke="{rim}" stroke-width="1.2"/>'
     '<path d="M30 8 H56 Q55 20 49 27 Q46 30 47 35 Q49 44 50 51 H36 Q37 44 39 35 Q40 30 37 27 Q31 20 30 8Z" fill="#fff" opacity=".3"/>'
     '<path d="M32 16 H54 Q53 22 48 27 Q45 30 46 35 Q48 44 49 50 H37 Q38 44 40 35 Q41 30 38 27 Q33 22 32 16Z" fill="#a8240f"/>'
     f'<path d="M30 8 H56" stroke="{rim}" stroke-width="2.4"/><path d="M33 11 Q34 22 39 27" stroke="#fff" stroke-width="2" fill="none" opacity=".55"/>'+extra+'</svg>')
LALE='<path d="M43 32 q-3 -4 0 -8 q3 4 0 8z M43 32 q-5 -1 -6 -5 q4 0 6 5z M43 32 q5 -1 6 -5 q-4 0 -6 5z" fill="#fff" opacity=".8"/>'
KRISTAL='<path d="M36 12 L40 26 M43 9 L43 26 M50 12 L46 26 M40 36 L46 46 M46 36 L40 46" stroke="#fff" stroke-width="1" opacity=".6"/>'
YAPRAK='<path d="M43 34 q-6 -6 0 -12 q6 6 0 12z" fill="#3f9b3a"/><path d="M43 34 v-11" stroke="#9ee49a" stroke-width=".8"/>'
cay_extra='''
Object.assign(G,{
 comboWin:2.6,combo:{tr:['Oh be!','Demli!','Tavşan kanı!','Ocak yanıyor!','Çay Ağası!'],en:['Ahh!','Well brewed!','Perfect tea!','Stove on fire!','Tea lord!']},
 nearMax:8,near:{tr:n=>'Sadece '+n+' bardak kalmıştı!',en:n=>'Only '+n+' glasses were left!'},
 goal:{tr:'Tepsideki bütün bardaklara çay doldur.',en:'Fill every glass on the tray with tea.'},
 boost:{price:120,tr:['Ek tepsi yeriyle başla','Bekleme tepsisinde 6. yer açık başlar.'],en:['Start with an extra slot','The waiting tray starts with a 6th slot.'],icon:'<svg viewBox="0 0 40 40"><ellipse cx="20" cy="30" rx="17" ry="6" fill="#3a2a22"/><ellipse cx="20" cy="28" rx="17" ry="6" fill="#8a6a3a"/><ellipse cx="20" cy="28" rx="11" ry="3.5" fill="#d9c08a"/><circle cx="30" cy="12" r="8" fill="#2fb36b"/><path d="M30 8v8M26 12h8" stroke="#fff" stroke-width="2.4"/></svg>',apply:()=>freeSlot()},
 streakBonus:()=>freeSlot(),streakLbl:{tr:'bedava tepsi yeri',en:'free tray slot'},
 event:{tr:['Çay Festivali','Rize\\'de hasat zamanı! 5 masada çayları yetiştir, özel Rize Hatırası bardağını kazan.'],en:['Tea Festival','Harvest time in Rize! Serve 5 tables to win the exclusive Rize Keepsake glass.']},
 shop:[
  {id:'altin',tr:'Altın yaldız',en:'Gold rim',price:0,svg:'%s'},
  {id:'gumus',tr:'Gümüş yaldız',en:'Silver rim',price:250,svg:'%s'},
  {id:'lale',tr:'Lale desenli',en:'Tulip motif',price:400,svg:'%s'},
  {id:'kristal',tr:'Kristal kesim',en:'Crystal cut',price:700,svg:'%s'},
  {id:'rize',tr:'Rize Hatırası',en:'Rize Keepsake',price:0,ev:true,svg:'%s'}]
});
function freeSlot(){if(tray.length<7)tray.push(null)}
const RIM=()=>({gumus:'#dfe5ec',kristal:'#eef4ff',rize:'#7fdc7a'})[save.equip]||'#e8c25a';
''' % (mini_glass('#e8c25a'),mini_glass('#dfe5ec'),mini_glass('#e8c25a',LALE),mini_glass('#eef4ff',KRISTAL),mini_glass('#7fdc7a',YAPRAK))
cay_motif=r'''
  if(save.equip==='lale'){g.fillStyle='rgba(255,255,255,.75)';const lx=x,ly=y-h*.15,q=s*.07;g.beginPath();g.moveTo(lx,ly+q);g.quadraticCurveTo(lx-q*1.4,ly-q*.4,lx,ly-q*1.4);g.quadraticCurveTo(lx+q*1.4,ly-q*.4,lx,ly+q);g.fill()}
  if(save.equip==='kristal'){g.strokeStyle='rgba(255,255,255,.5)';g.lineWidth=Math.max(.6,s*.012);g.beginPath();g.moveTo(x-s*.18,y-h*.9);g.lineTo(x-s*.08,y-h*.1);g.moveTo(x,y-h*.95);g.lineTo(x,y-h*.1);g.moveTo(x+s*.18,y-h*.9);g.lineTo(x+s*.08,y-h*.1);g.stroke()}
  if(save.equip==='rize'){g.fillStyle='#3f9b3a';const lx=x,ly=y-h*.2,q=s*.08;g.beginPath();g.moveTo(lx,ly+q);g.quadraticCurveTo(lx-q,ly,lx,ly-q);g.quadraticCurveTo(lx+q,ly,lx,ly+q);g.fill()}
'''
# ---- simit
def mini_awn(a,b2):
    st=''.join(f'<path d="M{6+i*15} 10 h15 v16 q-7.5 8 -15 0z" fill="{a if i%2==0 else b2}"/>' for i in range(5))
    return '<svg viewBox="0 0 86 64"><rect x="4" y="6" width="78" height="5" rx="2" fill="#5a3418"/>'+st+'<rect x="10" y="34" width="66" height="22" rx="4" fill="#8a5a32"/><ellipse cx="30" cy="40" rx="9" ry="4.5" fill="#b9652a"/><ellipse cx="30" cy="39.4" rx="3" ry="1.3" fill="#2a1a0e"/><ellipse cx="54" cy="40" rx="9" ry="4.5" fill="#f2c063"/><ellipse cx="54" cy="39.4" rx="3" ry="1.3" fill="#2a1a0e"/></svg>'
AWN={'kirmizi':('#d63a2f','#ffffff'),'mavi':('#2f7de1','#ffffff'),'yesil':('#2fb36b','#ffffff'),'turuncu':('#ff8a2a','#2b3a66'),'mor':('#9a5ae0','#ffe9a8'),'adalar':('#1fb5b0','#fff6d8')}
simit_extra='''
Object.assign(G,{
 comboWin:7,combo:{tr:['Taze!','Sıcak sıcak!','Fırından!','Usta işi!','Simit kralı!'],en:['Fresh!','Piping hot!','Oven fresh!','Master work!','Simit king!']},
 nearMax:3,near:{tr:n=>'Sadece '+n+' sırık kalmıştı!',en:n=>'Only '+n+' poles were left!'},
 goal:{tr:'Her sırığa tek çeşit simit diz.',en:'Sort the poles so each holds one kind.'},
 boost:{price:150,tr:['Boş sırıkla başla','Bölüme fazladan bir boş sırık ile başlarsın.'],en:['Start with an empty pole','You begin with one extra empty pole.'],icon:'<svg viewBox="0 0 40 40"><rect x="8" y="32" width="18" height="5" rx="2" fill="#5a3418"/><rect x="15" y="6" width="4" height="27" rx="2" fill="#e0b070"/><circle cx="30" cy="12" r="8" fill="#2fb36b"/><path d="M30 8v8M26 12h8" stroke="#fff" stroke-width="2.4"/></svg>',apply:()=>addPole()},
 streakBonus:()=>{freeUndo+=2},streakLbl:{tr:'+2 bedava geri alma',en:'+2 free undos'},
 event:{tr:['Sabah Vapuru','Vapur kalkmadan simitleri yetiştir! 5 tezgahı bitir, özel Adalar tentesini kazan.'],en:['Morning Ferry','Sell out before the ferry leaves! Finish 5 stalls to win the exclusive Islands awning.']},
 shop:[
  {id:'kirmizi',tr:'Kırmızı tente',en:'Red awning',price:0,svg:'%s'},
  {id:'mavi',tr:'Mavi tente',en:'Blue awning',price:250,svg:'%s'},
  {id:'yesil',tr:'Yeşil tente',en:'Green awning',price:400,svg:'%s'},
  {id:'turuncu',tr:'Turuncu lacivert',en:'Orange & navy',price:600,svg:'%s'},
  {id:'mor',tr:'Mor saray',en:'Palace purple',price:900,svg:'%s'},
  {id:'adalar',tr:'Adalar tentesi',en:'Islands awning',price:0,ev:true,svg:'%s'}]
});
const AWN=%s;
''' % tuple([mini_awn(*AWN[k]) for k in ['kirmizi','mavi','yesil','turuncu','mor','adalar']]+[str({k:list(v) for k,v in AWN.items()}).replace("'",'"')])
cay_extra += r'''
function dubleSpr(ci,full){const sz=Math.round(cs);return spr('db'+ci+full+sz+save.equip,sz,sz,g=>{
  const c=COL[ci],x=sz/2-sz*.04,s=sz*.95,top=sz*.1,bot=sz*.8,w1=s*.27,w2=s*.235,sy=bot+s*.04;
  g.fillStyle='rgba(0,0,0,.28)';g.beginPath();g.ellipse(x+1+sz*.04,sy+2,s*.42,s*.1,0,0,7);g.fill();
  let gr=g.createRadialGradient(x,sy,1,x,sy,s*.42);gr.addColorStop(0,mix(c.c,'w',.25));gr.addColorStop(.7,c.c);gr.addColorStop(1,c.d);g.fillStyle=gr;g.beginPath();g.ellipse(x+sz*.04,sy,s*.42,s*.105,0,0,7);g.fill();
  g.strokeStyle=RIM();g.lineWidth=1;g.beginPath();g.ellipse(x+sz*.04,sy,s*.35,s*.08,0,0,7);g.stroke();
  g.strokeStyle='rgba(255,255,255,.9)';g.lineWidth=Math.max(1.6,s*.065);g.beginPath();g.arc(x+w1+s*.015,(top+bot)/2-s*.02,s*.14,-Math.PI/2.1,Math.PI/2.1);g.stroke();
  const P=()=>{g.beginPath();g.moveTo(x-w1,top);g.lineTo(x+w1,top);g.lineTo(x+w2,bot);g.quadraticCurveTo(x,bot+s*.04,x-w2,bot);g.closePath()};
  g.save();P();g.clip();g.fillStyle='rgba(255,255,255,.14)';g.fillRect(0,0,sz,sz);
  const lvl=full?top+s*.07:top+(bot-top)*.45;gr=g.createLinearGradient(0,lvl,0,bot);gr.addColorStop(0,mix(c.c,'w',.13));gr.addColorStop(1,full?c.d:mix(c.c,'b',.18));g.fillStyle=gr;g.fillRect(0,lvl,sz,sz);g.fillStyle=mix(c.c,'w',.55);g.fillRect(0,lvl,sz,Math.max(1,s*.03));
  gr=g.createLinearGradient(x-w1,0,x+w1,0);gr.addColorStop(0,'rgba(255,255,255,.35)');gr.addColorStop(.25,'rgba(255,255,255,0)');gr.addColorStop(.8,'rgba(255,255,255,0)');gr.addColorStop(1,'rgba(255,255,255,.25)');g.fillStyle=gr;g.fillRect(0,0,sz,sz);g.restore();
  g.lineWidth=Math.max(1,s*.03);g.strokeStyle='rgba(255,255,255,.9)';P();g.stroke();
  g.strokeStyle=RIM();g.lineWidth=Math.max(1.4,s*.055);g.beginPath();g.moveTo(x-w1,top);g.lineTo(x+w1,top);g.stroke();
  g.lineWidth=Math.max(1,s*.03);g.beginPath();g.moveTo(x-w1*.98,top+(bot-top)*.28);g.lineTo(x+w1*.98,top+(bot-top)*.28);g.stroke();
  g.fillStyle='rgba(255,255,255,.7)';rrg(g,x-w1*.72,top+s*.06,s*.05,(bot-top)*.72,s*.025);g.fill();
})}
function semSpr(ci){return spr('sem'+ci,64,64,g=>{
  const c=COL[ci],x=30,y=34;
  g.fillStyle='rgba(0,0,0,.35)';g.beginPath();g.ellipse(x+2,y+24,17,4.5,0,0,7);g.fill();
  let gr=g.createLinearGradient(x-14,0,x+14,0);gr.addColorStop(0,'#5a4a2a');gr.addColorStop(.5,'#f1d27a');gr.addColorStop(1,'#5a4a2a');g.fillStyle=gr;g.beginPath();g.moveTo(x-10,y+14);g.lineTo(x+10,y+14);g.lineTo(x+14,y+23);g.lineTo(x-14,y+23);g.fill();
  gr=g.createLinearGradient(x-14,0,x+14,0);gr.addColorStop(0,c.d);gr.addColorStop(.35,mix(c.c,'w',.45));gr.addColorStop(.6,c.c);gr.addColorStop(1,c.d);rrg(g,x-14,y-12,28,27,6);g.fillStyle=gr;g.fill();g.strokeStyle=mix(c.d,'b',.3);g.lineWidth=1.3;g.stroke();
  g.fillStyle='#e8c25a';g.fillRect(x-14,y-8,28,2.4);g.fillRect(x-14,y+9,28,2.4);
  g.fillStyle='#d9b25a';rrg(g,x-22,y+1,9,4,2);g.fill();g.fillRect(x-22,y+4,3,4);
  g.strokeStyle='#3a3a3a';g.lineWidth=2.2;g.beginPath();g.arc(x-15,y-3,4,Math.PI*.5,Math.PI*1.5);g.stroke();g.beginPath();g.arc(x+15,y-3,4,-Math.PI*.5,Math.PI*.5);g.stroke();
  g.fillStyle='#b8913f';rrg(g,x-6,y-17,12,6,2);g.fill();
  gr=g.createRadialGradient(x-3,y-24,1,x,y-21,9);gr.addColorStop(0,'#fff');gr.addColorStop(.4,mix(c.c,'w',.6));gr.addColorStop(1,c.c);g.beginPath();g.ellipse(x,y-22,8,6,0,0,7);g.fillStyle=gr;g.fill();g.strokeStyle=mix(c.d,'b',.3);g.lineWidth=1;g.stroke();
  g.fillStyle='#e8c25a';g.beginPath();g.arc(x,y-29,2.3,0,7);g.fill();
  g.fillStyle='rgba(255,255,255,.55)';g.beginPath();g.ellipse(x-7,y-1,2.4,8,0,0,7);g.fill();
})}
'''
simit_extra += r'''
var BIGK=new Set();
'''
inecek_extra += r'''
const LX0=26,LX1=374,LW=LX1-LX0;
let SMOKE=[],ambT=performance.now();
function lotSpr(){return spr('lot'+lanes.length+'_'+bays.length+save.lang+curTh.id,W,H,g=>{
  g.drawImage(bgSpr(),0,0,W,H);
  const T=curTh,L=T.lot||{k:'asphalt',c:T.as},Y0=66,Y1=428;
  g.save();g.beginPath();g.rect(LX0,Y0,LW,Y1-Y0);g.clip();
  let gr=g.createLinearGradient(0,Y0,0,Y1);gr.addColorStop(0,L.c[0]);gr.addColorStop(1,L.c[1]);g.fillStyle=gr;g.fillRect(LX0,Y0,LW,Y1-Y0);
  if(L.k==='cobble'){for(let y=Y0;y<Y1+10;y+=9)for(let x=LX0-6+((y/9)%2)*5;x<LX1+6;x+=10){const v=Math.random();g.fillStyle=v<.33?mix(L.c[0],'w',.12):v<.66?L.c[1]:mix(L.c[0],'b',.12);rrg(g,x+.8,y+.8,8.4,7.4,3);g.fill();g.fillStyle='rgba(255,255,255,.12)';g.fillRect(x+2,y+1.5,5,1.2)}}
  else if(L.k==='paver'){for(let y=Y0,r=0;y<Y1;y+=16,r++)for(let x=LX0-(r%2)*16;x<LX1;x+=32){const v=Math.random()*.1;g.fillStyle=mix(L.c[r%2],'w',v);g.fillRect(x+1,y+1,30,14);g.fillStyle='rgba(255,255,255,.14)';g.fillRect(x+1,y+1,30,1.2);g.fillStyle='rgba(0,0,0,.12)';g.fillRect(x+1,y+13.8,30,1.2)}}
  else{for(let i=0;i<2200;i++){g.fillStyle=Math.random()<.5?'rgba(255,255,255,.05)':'rgba(0,0,0,.1)';g.fillRect(LX0+Math.random()*LW,Y0+Math.random()*(Y1-Y0),1.3,1.3)}
    if(L.k==='wet'){for(let i=0;i<10;i++){const x=LX0+Math.random()*LW,y=Y0+20+Math.random()*320,pg=g.createRadialGradient(x,y,2,x,y,40);pg.addColorStop(0,'rgba(170,200,230,.22)');pg.addColorStop(1,'rgba(170,200,230,0)');g.fillStyle=pg;g.beginPath();g.ellipse(x,y,44,13,0,0,7);g.fill()}for(let i=0;i<24;i++){g.fillStyle='rgba(200,220,255,.06)';g.fillRect(LX0+Math.random()*LW,Y0,1.5+Math.random()*3,Y1-Y0)}}
    if(L.k==='snow'){for(let i=0;i<26;i++){g.fillStyle='rgba(255,255,255,'+(.25+Math.random()*.4)+')';g.beginPath();g.ellipse(LX0+Math.random()*LW,Y0+Math.random()*(Y1-Y0),8+Math.random()*22,3+Math.random()*6,Math.random(),0,7);g.fill()}}}
  g.save();g.font='800 44px "Baloo 2",sans-serif';g.textAlign='center';g.fillStyle=L.k==='paver'||L.k==='cobble'?'rgba(255,255,255,.10)':'rgba(255,255,255,.06)';const nm=G.hoods.find(h=>h.th===T);g.fillText((nm?nm.tr:G.event[save.lang][0]).toLocaleUpperCase('tr'),W/2,250);g.restore();
  g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=2.4;
  for(let l=1;l<lanes.length;l++){const x=LX0+l*LW/lanes.length;g.setLineDash([18,10]);g.beginPath();g.moveTo(x,Y0+4);g.lineTo(x,Y1-6);g.stroke()}g.setLineDash([]);
  g.fillStyle='rgba(255,255,255,.55)';for(let l=0;l<lanes.length;l++){const x=LX0+(l+.5)*LW/lanes.length;g.beginPath();g.moveTo(x-6,Y1-18);g.lineTo(x+6,Y1-18);g.lineTo(x+6,Y1-12);g.lineTo(x+10,Y1-12);g.lineTo(x,Y1-3);g.lineTo(x-10,Y1-12);g.lineTo(x-6,Y1-12);g.fill()}
  gr=g.createLinearGradient(0,Y0,0,Y0+24);gr.addColorStop(0,'rgba(0,0,0,.35)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(LX0,Y0,LW,24);
  g.restore();
  for(const[x0,x1,ed]of[[0,LX0,LX0],[LX1,W,LX1]]){gr=g.createLinearGradient(x0,0,x1,0);gr.addColorStop(0,T.sw[1]);gr.addColorStop(1,T.sw[0]);g.fillStyle=gr;g.fillRect(x0,62,x1-x0,366);for(let y=62;y<428;y+=22){g.fillStyle='rgba(0,0,0,.1)';g.fillRect(x0,y,x1-x0,1.2)}const cg=g.createLinearGradient(ed-3,0,ed+3,0);cg.addColorStop(0,'#cfc8b8');cg.addColorStop(1,'#7f7767');g.fillStyle=cg;g.fillRect(ed-2.5,62,5,366)}
  const prop=T.prop||'tree';
  for(let y=96,i=0;y<420;y+=78,i++)for(const x of[11,W-11]){
    g.fillStyle='rgba(0,0,0,.28)';g.beginPath();g.ellipse(x+6,y+8,prop==='lamp'?6:17,prop==='lamp'?3:12,0,0,7);g.fill();
    if(prop==='palm'){g.fillStyle='#6a4a2a';g.beginPath();g.arc(x,y,3.5,0,7);g.fill();for(let a=0;a<8;a++){const an=a*.785+i*.3;g.fillStyle=a%2?'#2f8a3a':'#3fae4a';g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+Math.cos(an+.3)*12,y+Math.sin(an+.3)*12,x+Math.cos(an)*20,y+Math.sin(an)*20);g.quadraticCurveTo(x+Math.cos(an-.3)*12,y+Math.sin(an-.3)*12,x,y);g.fill()}}
    else if(prop==='rock'){const rg=g.createRadialGradient(x-4,y-4,2,x,y,15);rg.addColorStop(0,'#f0d8b8');rg.addColorStop(1,'#a8825e');g.fillStyle=rg;g.beginPath();g.arc(x,y,14,0,7);g.fill();g.fillStyle='#5a3e2a';g.beginPath();g.arc(x,y,6,0,7);g.fill();g.fillStyle='rgba(255,255,255,.25)';g.beginPath();g.arc(x-2,y-2,3,0,7);g.fill()}
    else if(prop==='tea'){for(let k=0;k<3;k++){const tg=g.createRadialGradient(x-3,y-10+k*10-3,1,x,y-10+k*10,9);tg.addColorStop(0,'#7fd06a');tg.addColorStop(1,'#2f7a32');g.fillStyle=tg;g.beginPath();g.arc(x,y-10+k*10,9,0,7);g.fill()}}
    else if(prop==='lamp'){const lg=g.createRadialGradient(x,y,1,x,y,26);lg.addColorStop(0,'rgba(255,220,140,.55)');lg.addColorStop(1,'rgba(255,220,140,0)');g.fillStyle=lg;g.beginPath();g.arc(x,y,26,0,7);g.fill();g.fillStyle='#2a2f38';g.beginPath();g.arc(x,y,5,0,7);g.fill();g.fillStyle='#ffe7a8';g.beginPath();g.arc(x,y,3,0,7);g.fill()}
    else{const snow=prop==='snowtree',tg=g.createRadialGradient(x-5,y-5,2,x,y,17);tg.addColorStop(0,snow?'#ffffff':'#6fc46a');tg.addColorStop(.6,snow?'#dfe8f0':'#3a9a4a');tg.addColorStop(1,snow?'#9fb2c4':'#236a32');g.fillStyle=tg;g.beginPath();g.arc(x,y,16,0,7);g.fill();if(snow){g.fillStyle='rgba(60,110,80,.55)';for(let a=0;a<6;a++){g.beginPath();g.arc(x+Math.cos(a)*9,y+Math.sin(a)*9,3,0,7);g.fill()}}}
  }
  if(T.deco==='snow'){g.fillStyle='rgba(255,255,255,.95)';for(const ex of[LX0,LX1])for(let y=70;y<424;y+=18+Math.random()*16){g.beginPath();g.ellipse(ex,y,7+Math.random()*4,10+Math.random()*8,0,0,7);g.fill()}}
  if(T.bunting){for(let k=0;k<2;k++){const yb=78+k*170;g.strokeStyle='rgba(255,255,255,.6)';g.lineWidth=1;g.beginPath();g.moveTo(0,yb);g.quadraticCurveTo(W/2,yb+22,W,yb);g.stroke();for(let i=0;i<16;i++){const tt=(i+.5)/16,bx=tt*W,by=yb+Math.sin(tt*Math.PI)*11;g.fillStyle=['#e8423b','#f5c518','#2f7de1','#2fb36b'][i%4];g.beginPath();g.moveTo(bx-6,by);g.lineTo(bx+6,by);g.lineTo(bx,by+11);g.fill()}}}
})}
function ambLow(){
  const A=curTh.amb;if(A!=='cloud'&&A!=='balloon')return;
  for(let i=0;i<3;i++){const sp=A==='balloon'?9:14,x=((clock*sp+i*170)%(W+260))-130,y=120+i*110+Math.sin(clock*.3+i)*20;
    const r=A==='balloon'?26:70;const gg=ctx.createRadialGradient(x,y,2,x,y,r);gg.addColorStop(0,A==='balloon'?'rgba(20,10,30,.28)':'rgba(10,20,30,.18)');gg.addColorStop(1,'rgba(0,0,0,0)');ctx.fillStyle=gg;ctx.beginPath();ctx.ellipse(x,y,r,r*(A==='balloon'?1:.6),0,0,7);ctx.fill()}
}
function ambHigh(){
  const now=performance.now(),dt=Math.min(.05,(now-ambT)/1000);ambT=now;
  for(let i=SMOKE.length-1;i>=0;i--){const s=SMOKE[i];s.t+=dt;s.x+=s.vx*dt;s.y+=s.vy*dt;s.r+=dt*14;if(s.t>1.1){SMOKE.splice(i,1);continue}ctx.fillStyle='rgba(190,195,205,'+(.45*(1-s.t/1.1))+')';ctx.beginPath();ctx.arc(s.x,s.y,s.r,0,7);ctx.fill()}
  if(curTh.amb==='gull'){ctx.strokeStyle='rgba(255,255,255,.9)';ctx.lineWidth=2;ctx.lineCap='round';for(let i=0;i<2;i++){const x=((clock*38+i*260)%(W+120))-60,y=110+i*150+Math.sin(clock*1.3+i*2)*14,w=Math.sin(clock*8+i*3)*5;ctx.fillStyle='rgba(0,0,0,.16)';ctx.beginPath();ctx.ellipse(x+18,y+30,8,2.5,0,0,7);ctx.fill();ctx.beginPath();ctx.moveTo(x-10,y-w);ctx.quadraticCurveTo(x-4,y-6,x,y);ctx.quadraticCurveTo(x+4,y-6,x+10,y-w);ctx.stroke()}}
}
'''
cay_extra += r'''
function fincanSpr(ci,full){const sz=Math.round(cs);return spr('fc'+ci+full+sz+save.equip,sz,sz,g=>{
  const c=COL[ci],x=sz/2-sz*.03,s=sz*.95,top=sz*.34,bot=sz*.74,w1=s*.24,w2=s*.19,sy=bot+s*.05;
  g.fillStyle='rgba(0,0,0,.28)';g.beginPath();g.ellipse(x+1+sz*.03,sy+2,s*.42,s*.1,0,0,7);g.fill();
  let gr=g.createRadialGradient(x,sy,1,x,sy,s*.42);gr.addColorStop(0,mix(c.c,'w',.35));gr.addColorStop(.7,c.c);gr.addColorStop(1,c.d);g.fillStyle=gr;g.beginPath();g.ellipse(x+sz*.03,sy,s*.42,s*.105,0,0,7);g.fill();
  g.strokeStyle=RIM();g.lineWidth=Math.max(1,s*.025);g.beginPath();g.ellipse(x+sz*.03,sy,s*.37,s*.085,0,0,7);g.stroke();
  g.strokeStyle=c.d;g.lineWidth=Math.max(1.6,s*.06);g.beginPath();g.arc(x+w1+s*.04,(top+bot)/2,s*.09,-Math.PI/2.2,Math.PI/2.2);g.stroke();
  gr=g.createLinearGradient(x-w1,0,x+w1,0);gr.addColorStop(0,c.d);gr.addColorStop(.3,mix(c.c,'w',.4));gr.addColorStop(.55,c.c);gr.addColorStop(1,c.d);
  g.beginPath();g.moveTo(x-w1,top);g.lineTo(x+w1,top);g.lineTo(x+w2,bot);g.quadraticCurveTo(x,bot+s*.05,x-w2,bot);g.closePath();g.fillStyle=gr;g.fill();
  g.strokeStyle=RIM();g.lineWidth=Math.max(1,s*.025);g.beginPath();g.moveTo(x-w1*.96,top+(bot-top)*.55);g.lineTo(x+w1*.96,top+(bot-top)*.55);g.stroke();
  g.fillStyle='rgba(255,255,255,.85)';for(let k=-1;k<=1;k++){g.beginPath();g.arc(x+k*w1*.5,top+(bot-top)*.3,s*.022,0,7);g.fill()}
  g.fillStyle=full?'#3a2210':'#f4efe6';g.beginPath();g.ellipse(x,top,w1,s*.07,0,0,7);g.fill();
  if(full){g.fillStyle='#c8945e';g.beginPath();g.ellipse(x,top+.5,w1*.82,s*.05,0,0,7);g.fill();g.fillStyle='#e8c08a';for(let k=0;k<6;k++){g.beginPath();g.arc(x-w1*.5+k*w1*.2,top+(k%2?.8:-.4),s*.012,0,7);g.fill()}}
  else{g.fillStyle='rgba(0,0,0,.12)';g.beginPath();g.ellipse(x,top+s*.02,w1*.8,s*.045,0,0,7);g.fill()}
  g.strokeStyle=RIM();g.lineWidth=Math.max(1.2,s*.04);g.beginPath();g.ellipse(x,top,w1,s*.07,0,0,7);g.stroke();
  g.fillStyle='rgba(255,255,255,.55)';rrg(g,x-w1*.7,top+s*.05,s*.04,(bot-top)*.75,s*.02);g.fill();
})}
function cezveSpr(ci){return spr('cz'+ci,64,64,g=>{
  const c=COL[ci],x=34,y=38;
  g.fillStyle='rgba(0,0,0,.35)';g.beginPath();g.ellipse(x+1,y+17,15,4.5,0,0,7);g.fill();
  let gr=g.createLinearGradient(x-30,0,x-8,0);gr.addColorStop(0,c.d);gr.addColorStop(1,mix(c.c,'w',.2));
  g.save();g.translate(x-9,y-8);g.rotate(-.28);rrg(g,-24,-2.5,24,5,2.5);g.fillStyle=gr;g.fill();g.fillStyle='#e8c25a';g.fillRect(-4,-3,3,6);g.fillStyle=c.c;rrg(g,-26,-3.2,7,6.4,3);g.fill();g.restore();
  gr=g.createLinearGradient(x-14,0,x+14,0);gr.addColorStop(0,'#7a3a18');gr.addColorStop(.35,'#ffb07a');gr.addColorStop(.6,'#d0703a');gr.addColorStop(1,'#6a2a10');
  g.beginPath();g.moveTo(x-10,y-14);g.lineTo(x+10,y-14);g.quadraticCurveTo(x+7,y-6,x+14,y+6);g.quadraticCurveTo(x+15,y+15,x,y+15);g.quadraticCurveTo(x-15,y+15,x-14,y+6);g.quadraticCurveTo(x-7,y-6,x-10,y-14);g.closePath();g.fillStyle=gr;g.fill();g.strokeStyle='#5a2008';g.lineWidth=1;g.stroke();
  gr=g.createLinearGradient(x-14,0,x+14,0);gr.addColorStop(0,c.d);gr.addColorStop(.4,mix(c.c,'w',.35));gr.addColorStop(1,c.d);g.fillStyle=gr;g.beginPath();g.moveTo(x-12.6,y+1);g.lineTo(x+12.6,y+1);g.quadraticCurveTo(x+14,y+5,x+14.3,y+9);g.lineTo(x-14.3,y+9);g.quadraticCurveTo(x-14,y+5,x-12.6,y+1);g.fill();
  g.fillStyle='#fff3';for(let k=-2;k<=2;k++){g.beginPath();g.arc(x+k*5,y+5,1.2,0,7);g.fill()}
  g.fillStyle='#ffcf9a';g.beginPath();g.ellipse(x,y-14,10,2.6,0,0,7);g.fill();g.fillStyle='#3a2210';g.beginPath();g.ellipse(x,y-14,8.5,2,0,0,7);g.fill();g.fillStyle='#c8945e';g.beginPath();g.ellipse(x,y-14,6,1.3,0,0,7);g.fill();
  g.fillStyle='#ffcf9a';g.beginPath();g.moveTo(x+9,y-15);g.lineTo(x+14,y-17);g.lineTo(x+11,y-12);g.fill();
  g.fillStyle='rgba(255,255,255,.45)';g.beginPath();g.ellipse(x-7,y+2,2,7,.2,0,7);g.fill();
})}
'''
simit_extra += r'''
var MINIK=new Set();
const PT=p=>p.sis?2:p.thick?1:0;
function ringCls(t){return BIGK.has(t)?1:MINIK.has(t)?2:0}
function fits(t,p){const c=ringCls(t);return c===1?!!p.thick:c===2?!!p.sis:!p.sis}
function canMove(a,b){const A=poles[a],B=poles[b];if(a===b||!A.s.length||B.s.length>=CAP||A.done)return false;const t=A.s[A.s.length-1].t;if(!fits(t,B))return false;return!B.s.length||B.s[B.s.length-1].t===t}
function ruleMsg(a,b){const A=poles[a],B=poles[b];if(!A.s.length||B.s.length>=CAP)return false;const t=A.s[A.s.length-1].t,c=ringCls(t),tr=save.lang==='tr';let m=null;
  if(c===1&&!B.thick)m=tr?'Büyük halka kalın sırığa!':'Big rings need a thick pole!';else if(c===2&&!B.sis)m=tr?'Kokteyl simit ince şişe!':'Cocktail simits go on the skewer!';else if(c===0&&B.sis)m=tr?'Şiş sadece kokteyl simit için!':'Skewers are for cocktail simits only!';
  if(m){say(m,px[b],py[b]-CAP*RH-70);return true}return false}
function solvable(PP,limit){
  const P=PP.map(p=>({s:p.s.map(i=>i.t),th:!!p.thick,si:!!p.sis}));
  const fit=(t,p)=>BIGK.has(t)?p.th:MINIK.has(t)?p.si:!p.si;
  const key=()=>P.map(p=>(p.th?'T':p.si?'S':'N')+p.s.join('')).sort().join('|');
  const done=()=>P.every(p=>!p.s.length||(p.s.length===CAP&&p.s.every(t=>t===p.s[0])));
  const seen=new Set();let nodes=0,found=false;
  const dfs=()=>{if(found||nodes>limit)return;nodes++;if(done()){found=true;return}const k_=key();if(seen.has(k_))return;seen.add(k_);
    for(let a=0;a<P.length;a++){const A=P[a];if(!A.s.length)continue;if(A.s.length===CAP&&A.s.every(t=>t===A.s[0]))continue;const t=A.s[A.s.length-1];let run=0;for(let j=A.s.length-1;j>=0&&A.s[j]===t;j--)run++;
      for(let b=0;b<P.length;b++){if(a===b)continue;const B=P[b];if(B.s.length>=CAP||!fit(t,B))continue;if(B.s.length&&B.s[B.s.length-1]!==t)continue;if(!B.s.length&&run===A.s.length)continue;
        const n_=Math.min(run,CAP-B.s.length);const mv=A.s.splice(A.s.length-n_,n_);B.s.push(...mv);dfs();B.s.splice(B.s.length-n_,n_);A.s.push(...mv);if(found)return}}};
  dfs();return found;
}
function revealTops(){for(const p of poles){const t=p.s[p.s.length-1];if(t&&t.h){t.h=false;t.rv=.4}}}
function gen(idx){
  const dm=Dh(idx);k=Math.min(7,3+Math.floor(dm/4)+(idx%5===4?1:0));
  const bigK=idx>=30?(idx>=90?2:1):0,miniK=idx>=45?2:0,one=idx>=38;
  if(k-bigK-miniK<2)k=bigK+miniK+2;
  BIGK=new Set();MINIK=new Set();for(let i=0;i<bigK;i++)BIGK.add(k-1-i);for(let i=0;i<miniK;i++)MINIK.add(i);
  const mk=(a,ty)=>({s:a.map(t=>({t,y:0,x:0,j:0})),done:false,glow:0,thick:ty===1,sis:ty===2});
  for(let attempt=0;attempt<45;attempt++){
    let thick,norm,sis,tries=0;
    do{const bg=[],nm=[],mn=[];for(let i=0;i<k;i++)for(let j=0;j<CAP;j++)(BIGK.has(i)?bg:MINIK.has(i)?mn:nm).push(i);shuffle(nm);shuffle(mn);
      thick=[];if(bigK){const mx=shuffle(bg.concat(nm.splice(0,CAP)));for(let i=0;i<=bigK;i++)thick.push(mx.slice(i*CAP,i*CAP+CAP))}
      norm=[];for(let i=0;i<nm.length;i+=CAP)norm.push(nm.slice(i,i+CAP));
      sis=[];for(let i=0;i<mn.length;i+=CAP)sis.push(mn.slice(i,i+CAP));tries++}
    while(tries<80&&thick.concat(norm,sis).some(a=>a.every(t=>t===a[0])));
    poles=norm.map(a=>mk(a,0));thick.forEach((a,i)=>poles.splice(Math.min(poles.length,1+i*2),0,mk(a,1)));
    sis.forEach(a=>poles.push(mk(a,2)));poles.push(mk([],0));if(!one)poles.push(mk([],0));if(bigK)poles.push(mk([],1));if(miniK)poles.push(mk([],2));
    if(!one||solvable(poles,22000))break;
    if(attempt===44)poles.push(mk([],0));
  }
  {const pal=pickPal(k);poles.forEach(p=>p.s.forEach(it=>it.t=pal[it.t]));BIGK=new Set([...BIGK].map(t=>pal[t]));MINIK=new Set([...MINIK].map(t=>pal[t]))}
  if(idx>=20){const ph=(idx>=60?.3:.24)+(idx%5===4?.06:0);poles.forEach(p=>p.s.forEach((it,j)=>{if(j<p.s.length-1&&Math.random()<ph)it.h=true}))}
  sel=-1;hist=[];moves=0;freeUndo=3;extraUsed=false;adUsed=false;earned=0;winT=0;parts=[];bubbles=[];flying=[];
  layout(true);
}
KIND.push(
 {b:'#d9a066',d:'#8a5228',h:'#ffe0b8',t:'#ffffff',s:'glz',g:'#ff6f9f',x:'drizzle',xc:'#ffffff',tr:'Çilekli',en:'Strawberry'},
 {b:'#d9a066',d:'#8a5228',h:'#ffe0b8',t:'#3f7a2a',s:'glz',g:'#86c95a',x:'crumb',xc:'#3f7a2a',tr:'Fıstıklı',en:'Pistachio'},
 {b:'#e8d6b8',d:'#9a8466',h:'#fff6e6',t:'#1e2a4a',s:'glz',g:'#5a78c8',x:'poppy',xc:'#1e2a4a',tr:'Haşhaşlı',en:'Poppy seed'},
 {b:'#d9a066',d:'#8a5228',h:'#ffe0b8',t:'#ffffff',s:'glz',g:'#8a3fc0',x:'sparkle',xc:'#f0dcff',tr:'Böğürtlenli',en:'Blackberry'},
 {b:'#d9a066',d:'#8a5228',h:'#ffe0b8',t:'#7aa83a',s:'glz',g:'#ffe03a',x:'zest',xc:'#7aa83a',tr:'Limonlu',en:'Lemon'},
 {b:'#7a2a2a',d:'#4a1414',h:'#c85a5a',t:'#ffffff',s:'glz',g:'#d42a3a',x:'crumb',xc:'#fff4ee',tr:'Kırmızı kadife',en:'Red velvet'},
 {b:'#d9a066',d:'#8a5228',h:'#ffe0b8',t:'#3a2010',s:'glz',g:'#4fd0c0',x:'chips',xc:'#3a2010',tr:'Naneli',en:'Mint chip'});
KIND.push({b:'#c9a77a',d:'#8a6a42',h:'#efdcbc',t:'#8a6a42',s:'paper',tr:'?',en:'?'});
const MYS=KIND.length-1;
const KGRP=['brown','gold','dark','cream','brown','white','orange','pink','green','blue','purple','yellow','red','teal'];
function pickPal(n){const idx=shuffle(Array.from({length:MYS},(_,i)=>i)),used=new Set(),out=[];for(const i of idx){if(used.has(KGRP[i]))continue;used.add(KGRP[i]);out.push(i);if(out.length===n)break}return out}
var RSC=1.28;
/* ---- true 3D simit: ray-marched torus, lit per pixel, split into back/front halves so the pole passes through ---- */
const hx2=h=>[parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)];
function h2(a,b){const s=Math.sin(a*127.1+b*311.7)*43758.5453;return s-Math.floor(s)}
function vn(x,y){const ix=Math.floor(x),iy=Math.floor(y),fx=x-ix,fy=y-iy,a=h2(ix,iy),b=h2(ix+1,iy),c=h2(ix,iy+1),d=h2(ix+1,iy+1),ux=fx*fx*(3-2*fx),uy=fy*fy*(3-2*fy);return a+(b-a)*ux+(c-a)*uy+(a-b-c+d)*ux*uy}
const RW=64,RHh=50;
function ringBake(t){
  const key='r3d'+t;if(SC[key])return SC[key];
  const kd=KIND[t],q=Math.min(4.2,S*DPR*1.4),cw=Math.ceil(RW*q),ch=Math.ceil(RHh*q);
  const mkc=()=>{const c=document.createElement('canvas');c.width=cw;c.height=ch;c.w=RW;c.h=RHh;return c};
  const cb=mkc(),cf=mkc(),xb=cb.getContext('2d'),xf=cf.getContext('2d'),ib=xb.createImageData(cw,ch),fr=xf.createImageData(cw,ch),B=ib.data,F=fr.data;
  const R=18.5,r=8.6,ph=.56,sp=Math.sin(ph),cp=Math.cos(ph);
  const nl=(a,b,c)=>{const l=Math.hypot(a,b,c);return[a/l,b/l,c/l]},Lv=nl(-.5,.85,-.6),V=[0,sp,-cp],Hv=nl(Lv[0]+V[0],Lv[1]+V[1],Lv[2]+V[2]);
  const base=hx2(kd.b),dark=hx2(kd.d),hi=hx2(kd.h),top=hx2(kd.t),seed=[246,228,190];
  const SPR=[[238,90,138],[74,163,230],[246,211,58],[90,196,106],[166,108,240]];
  for(let py=0;py<ch;py++){const sy=-(py/q-RHh/2);
    for(let px=0;px<cw;px++){const sx=px/q-RW/2;if(sx>R+r+.6||sx<-R-r-.6)continue;
      const oy=sy*cp+40*sp,oz=sy*sp-40*cp;let tt=0,hit=false,x=sx,y=0,z=0;
      for(let s=0;s<70;s++){y=oy-tt*sp;z=oz+tt*cp;const lq=Math.sqrt(x*x+z*z)-R,d=Math.sqrt(lq*lq+y*y)-r;if(d<.008){hit=true;break}tt+=d;if(tt>95)break}
      if(!hit)continue;
      const len=Math.sqrt(x*x+z*z),cx=x/len*R,cz=z/len*R,n=[(x-cx)/r,y/r,(z-cz)/r];
      const u=Math.atan2(z,x),v=Math.atan2(y,len-R),ny=n[1];
      let al=base.slice(),ks=.18,sh=18,cn=.9+.2*vn(u*14,v*4)+.06*(h2(px,py)-.5);
      const toast=Math.max(0,ny);al=al.map((c,i)=>c+(dark[i]-c)*toast*toast*.45);
      if(ny<-.35)al=al.map((c,i)=>c+(hi[i]-c)*.35*(-ny-.35));
      const s_=kd.s,uu=(u+Math.PI)/(2*Math.PI),vv=(v+Math.PI)/(2*Math.PI);
      if(s_==='seed'){ks=.32;sh=26;if(ny>-.25){const gu=uu*46,gv=vv*15,cu=Math.floor(gu),cv=Math.floor(gv),hh=h2(cu,cv);if(hh<.82){const ox=.5+(h2(cu+7,cv)-.5)*.5,oy2=.5+(h2(cu,cv+5)-.5)*.5,ang=h2(cu+3,cv+9)*3.14,dx=gu-cu-ox,dy=(gv-cv-oy2)*1.6,rx=dx*Math.cos(ang)+dy*Math.sin(ang),ry=-dx*Math.sin(ang)+dy*Math.cos(ang);if(rx*rx/.1+ry*ry/.03<1){al=seed.map((c,i)=>c*(.92+.16*h2(cu,cv+1)));ks=.5;sh=40;cn=1}}}}
      else if(s_==='gloss'){ks=.75;sh=48;al=al.map((c,i)=>c+(hi[i]-c)*Math.max(0,ny)*.3)}
      else if(s_==='drip'){const edge=-.08+.14*Math.sin(u*9)+.08*Math.sin(u*23),dc=Math.floor(uu*16),drip=h2(dc,3)>.5&&Math.abs(uu*16-dc-.5)<.22&&ny>-.6-.25*h2(dc,8);if(ny>edge||drip){al=dark.map(c=>c*1.05);ks=.85;sh=60;cn=1}}
      else if(s_==='cheese'){const nz=vn(uu*22,vv*7);if(ny>-.1&&nz>.55){const k2=(nz-.55)/.45;al=[255,180+40*k2,60+40*k2];ks=.6;sh=40;cn=1}}
      else if(s_==='olive'){if(ny>-.3){const gu=uu*34,gv=vv*11,cu=Math.floor(gu),cv=Math.floor(gv);if(h2(cu,cv)<.45){const dx=gu-cu-.5,dy=gv-cv-.5;if(dx*dx+dy*dy*2.5<.09){al=[44+20*h2(cu,1),42,30];ks=.7;sh=50;cn=1}}}}
      else if(s_==='sprinkle'){const edge=.05+.1*Math.sin(u*11);if(ny>edge){al=[255,243,247];ks=.35;sh=30;cn=1;const gu=uu*40,gv=vv*14,cu=Math.floor(gu),cv=Math.floor(gv);if(h2(cu,cv)<.5){const ang=h2(cu+1,cv)*3.14,dx=gu-cu-.5,dy=(gv-cv-.5)*1.5,rx=dx*Math.cos(ang)+dy*Math.sin(ang),ry=-dx*Math.sin(ang)+dy*Math.cos(ang);if(Math.abs(rx)<.32&&Math.abs(ry)<.1)al=SPR[Math.floor(h2(cv,cu)*5)].slice()}}}
      else if(s_==='glz'){const edge=-.06+.12*Math.sin(u*8)+.06*Math.sin(u*19),dc=Math.floor(uu*14),drip=h2(dc,5)>.55&&Math.abs(uu*14-dc-.5)<.2&&ny>-.55-.2*h2(dc,9);if(ny>edge||drip){al=hx2(kd.g);ks=.6;sh=50;cn=1;const xc=hx2(kd.xc),X=kd.x;
        if(X==='drizzle'){if(Math.sin(u*20+v*7)>.9)al=xc}else if(X==='crumb'){const gu=uu*44,gv=vv*14,cu=Math.floor(gu),cv=Math.floor(gv);if(h2(cu,cv)<.45){const dx=gu-cu-.5,dy=gv-cv-.5;if(dx*dx+dy*dy<.1){al=xc.map(c=>c*(.85+.3*h2(cu,cv+3)));ks=.2}}}else if(X==='poppy'){const gu=uu*90,gv=vv*28,cu=Math.floor(gu),cv=Math.floor(gv);if(h2(cu,cv)<.6){const dx=gu-cu-.5,dy=gv-cv-.5;if(dx*dx+dy*dy<.12){al=xc;ks=.4}}}else if(X==='sparkle'){if(h2(px,py)<.04){al=xc;ks=1;sh=80}}else if(X==='zest'){const gu=uu*50,gv=vv*16,cu=Math.floor(gu),cv=Math.floor(gv);if(h2(cu,cv)<.35){const ang=h2(cu+2,cv)*3.14,dx=gu-cu-.5,dy=gv-cv-.5,rx=dx*Math.cos(ang)+dy*Math.sin(ang),ry=-dx*Math.sin(ang)+dy*Math.cos(ang);if(Math.abs(rx)<.35&&Math.abs(ry)<.07)al=xc}}else if(X==='chips'){const gu=uu*36,gv=vv*12,cu=Math.floor(gu),cv=Math.floor(gv);if(h2(cu,cv)<.4){const dx=gu-cu-.5,dy=gv-cv-.5;if(Math.abs(dx)<.18&&Math.abs(dy)<.2){al=xc;ks=.5}}}}}
      else if(s_==='paper'){ks=.12;sh=12;const f=Math.sin(u*13+v*2.5);if(f>.82)al=al.map(c=>c*.8);if(Math.abs(Math.sin(u*2.0))<.06)al=[200,60,50]}
      else if(s_==='herb'){if(ny>-.3){const gu=uu*60,gv=vv*20,cu=Math.floor(gu),cv=Math.floor(gv);if(h2(cu,cv)<.28){const dx=gu-cu-.5,dy=gv-cv-.5;if(dx*dx+dy*dy<.08)al=h2(cu,cv+2)<.5?top.slice():[90,156,58]}}}
      const ndl=n[0]*Lv[0]+n[1]*Lv[1]+n[2]*Lv[2],dif=Math.max(0,(ndl+.3)/1.3);
      const inner=Math.min(1,Math.max(0,(len-R)/r*.5+.5));let ao=(.5+.5*inner)*(.72+.28*(ny*.5+.5));
      const nh=Math.max(0,n[0]*Hv[0]+n[1]*Hv[1]+n[2]*Hv[2]),spc=Math.pow(nh,sh)*ks*255,nv=Math.max(0,n[0]*V[0]+n[1]*V[1]+n[2]*V[2]),rim=Math.pow(1-nv,3)*.22;
      const o=(py*cw+px)*4,T=z<0?F:B;
      for(let i=0;i<3;i++){T[o+i]=Math.max(0,Math.min(255,al[i]*cn*(.3*ao+.92*dif*ao)+spc*(i===2?.9:1)+rim*[255,215,170][i]))}T[o+3]=255;
    }}
  xb.putImageData(ib,0,0);xf.putImageData(fr,0,0);
  return SC[key]={back:cb,front:cf,w:RW,h:RHh};
}
function ringShadow(){return spr('rsh',60,18,g=>{const gr=g.createRadialGradient(30,9,1,30,9,26);gr.addColorStop(0,'rgba(30,12,0,.55)');gr.addColorStop(1,'rgba(30,12,0,0)');g.fillStyle=gr;g.beginPath();g.ellipse(30,9,27,8,0,0,7);g.fill()})}
function selGlow(){return spr('selg',90,30,g=>{const gr=g.createRadialGradient(45,15,2,45,15,40);gr.addColorStop(0,'rgba(255,215,90,.85)');gr.addColorStop(1,'rgba(255,215,90,0)');g.fillStyle=gr;g.beginPath();g.ellipse(45,15,42,13,0,0,7);g.fill()})}
const PCOL=(ty,done)=>ty===2?['#59626c','#f8fbff','#6d7782']:ty===1?(done?['#a8782a','#ffe39a','#8a6020']:['#4a2a12','#b07a45','#3a200c']):(done?['#b88a3a','#ffe7a8','#a8782a']:['#8a5a2a','#ecc086','#6a3e18']);
const PSW=ty=>ty===1?7.5:ty===2?2.3:4.2;
function stickSeg(ty,done){return spr('seg'+ty+done,PSW(ty)*2+1,24,g=>{const c=PCOL(ty,done),sw=PSW(ty),gr=g.createLinearGradient(.5,0,sw*2+.5,0);gr.addColorStop(0,c[0]);gr.addColorStop(.38,c[1]);gr.addColorStop(1,c[2]);g.fillStyle=gr;g.fillRect(.5,0,sw*2,24)})}
function poleSpr(done,ty){return spr('pole3'+done+ty,64,POLE_H+24,g=>{
  const x=32,base=POLE_H+4,top=10,sw=PSW(ty),c=PCOL(ty,done);
  let gr=g.createRadialGradient(x,base+7,2,x,base+7,30);gr.addColorStop(0,'rgba(0,0,0,.5)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.beginPath();g.ellipse(x,base+7,30,8,0,0,7);g.fill();
  if(ty===2){gr=g.createLinearGradient(x-24,0,x+24,0);gr.addColorStop(0,'#5a636d');gr.addColorStop(.45,'#f4f7fa');gr.addColorStop(1,'#4e5660');g.fillStyle=gr;g.beginPath();g.ellipse(x,base+3,24,7.5,0,0,7);g.fill();gr=g.createRadialGradient(x-8,base-3,2,x,base,26);gr.addColorStop(0,'#ffffff');gr.addColorStop(1,'#aab3bd');g.fillStyle=gr;g.beginPath();g.ellipse(x,base,24,7,0,0,7);g.fill();g.strokeStyle='rgba(0,0,0,.2)';g.lineWidth=.8;g.beginPath();g.ellipse(x,base,15,4.4,0,0,7);g.stroke()}
  else for(const[w2,h2_,c1,c2,yo]of[[27,9,'#3e2410','#7a4a22',4],[22,7,'#5a3418','#b07a45',-1],[13,4.6,'#6a3e1c','#d09a62',-6]]){gr=g.createLinearGradient(x-w2,0,x+w2,0);gr.addColorStop(0,c1);gr.addColorStop(.42,c2);gr.addColorStop(1,c1);g.fillStyle=gr;g.beginPath();g.ellipse(x,base+yo+2.5,w2,h2_,0,0,7);g.fill();const tg=g.createRadialGradient(x-w2*.3,base+yo-2,1,x,base+yo,w2);tg.addColorStop(0,c2);tg.addColorStop(1,c1);g.fillStyle=tg;g.beginPath();g.ellipse(x,base+yo,w2,h2_,0,0,7);g.fill();g.strokeStyle='rgba(255,230,190,.25)';g.lineWidth=.8;g.beginPath();g.ellipse(x,base+yo,w2*.96,h2_*.92,0,Math.PI*1.05,Math.PI*1.95);g.stroke()}
  gr=g.createLinearGradient(x-sw,0,x+sw,0);gr.addColorStop(0,c[0]);gr.addColorStop(.38,c[1]);gr.addColorStop(1,c[2]);rrg(g,x-sw,top,sw*2,base-top-6,sw);g.fillStyle=gr;g.fill();
  if(ty!==2){g.strokeStyle='rgba(60,30,10,.16)';g.lineWidth=.6;for(let k=0;k<4;k++){const xx=x-sw*.55+k*sw*.36;g.beginPath();g.moveTo(xx,top+4);g.bezierCurveTo(xx+.7,top+30,xx-.7,base-30,xx,base-8);g.stroke()}g.fillStyle=c[1];g.beginPath();g.ellipse(x,top+1,sw,sw*.42,0,0,7);g.fill()}
  if(ty===1){for(let yy=top+10;yy<base-16;yy+=20){const bg2=g.createLinearGradient(x-sw-1,0,x+sw+1,0);bg2.addColorStop(0,'#8a6a20');bg2.addColorStop(.4,'#fff0b0');bg2.addColorStop(1,'#8a6a20');g.fillStyle=bg2;rrg(g,x-sw-1.3,yy,sw*2+2.6,4,2);g.fill()}}
  if(ty===2){g.strokeStyle='#e4e9ef';g.lineWidth=2.2;g.beginPath();g.arc(x,top-2,5,0,7);g.stroke();g.strokeStyle='rgba(0,0,0,.25)';g.lineWidth=.8;g.beginPath();g.arc(x,top-1.4,5,.2,2.9);g.stroke()}
})}
function poleGlow(){return poleGlowOld()}
function drawPole(i){
  const p=poles[i],x=px[i]+(shake.i===i&&shake.t>0?Math.sin(shake.t*60)*4:0),y=py[i],ty=PT(p);
  if(p.done){ctx.globalAlpha=.3+p.glow*.6+Math.sin(clock*3)*.1;blit(poleGlow(),x,y-POLE_H/2+4);ctx.globalAlpha=1}
  if(i===sel){ctx.globalAlpha=.55+Math.sin(clock*8)*.25;blit(selGlow(),x,y+3);ctx.globalAlpha=1}
  blit(poleSpr(p.done?1:0,ty),x,y-POLE_H/2+8);
  const seg=stickSeg(ty,p.done?1:0);
  for(const it of p.s){const pop=it.rv>0?1+.22*Math.sin(it.rv/.4*Math.PI):1,sc=1.28*pop*(p.done?1+p.glow*.1:1)*(BIGK.has(it.t)?1.17:MINIK.has(it.t)?.7:1),rx=it.x-px[i]+x,l=it.land>0?Math.sin(it.land/.22*Math.PI):0,sx=sc*(1+.07*l),sy=sc*(1-.1*l),on=Math.abs(it.x-px[i])<3,rb=ringBake(it.h?MYS:it.t);
    ctx.globalAlpha=.6;blit(ringShadow(),rx,it.y+13*sc,sc);ctx.globalAlpha=1;
    ctx.drawImage(rb.back,rx-rb.w*sx/2,it.y-rb.h*sy/2,rb.w*sx,rb.h*sy);
    if(on)ctx.drawImage(seg,x-seg.w/2,it.y-25*sy+1.5,seg.w,25*sy-1.5+7*sc);
    ctx.drawImage(rb.front,rx-rb.w*sx/2,it.y-rb.h*sy/2,rb.w*sx,rb.h*sy);
    if(it.h){const qy=it.y+14.5*sc;ctx.fillStyle='rgba(0,0,0,.3)';ctx.beginPath();ctx.arc(rx,qy+1,6.4*sc,0,7);ctx.fill();ctx.fillStyle='#c8332f';ctx.beginPath();ctx.arc(rx,qy,6.2*sc,0,7);ctx.fill();ctx.strokeStyle='#ffd9c0';ctx.lineWidth=1;ctx.stroke();ctx.font='800 '+Math.round(10*sc)+'px "Baloo 2",sans-serif';ctx.textAlign='center';ctx.fillStyle='#fff';ctx.fillText('?',rx,qy+3.6*sc)}
    if(it.rv>0){ctx.globalAlpha=it.rv/.4;ctx.fillStyle='#fff3b0';for(let q=0;q<6;q++){const a=q*1.047+clock*4;ctx.beginPath();ctx.arc(rx+Math.cos(a)*26*sc,it.y+Math.sin(a)*10*sc,2.2,0,7);ctx.fill()}ctx.globalAlpha=1}}
  if(p.done){const lbl=save.lang==='tr'?KIND[p.s[0].t].tr:KIND[p.s[0].t].en;ctx.font='800 12px "Baloo 2",sans-serif';const w=ctx.measureText(lbl).width+14;rr(x-w/2,y+12,w,18,9);ctx.fillStyle='#ffd35a';ctx.fill();ctx.fillStyle='#3a2200';ctx.textAlign='center';ctx.fillText(lbl,x,y+25)}
}
function landFx(it){const kd=KIND[it.t];for(let j=0;j<3;j++)parts.push({x:it.x+(Math.random()-.5)*30,y:it.y+8,vx:(Math.random()-.5)*60,vy:-40-Math.random()*50,t:.4,c:kd.t,r:1+Math.random()*1.2})}
function steam(){for(let i=0;i<poles.length;i++){const p=poles[i];if(!p.done)continue;const x=px[i],y0=py[i]-22-(p.s.length-1)*RH-26;ctx.strokeStyle='rgba(255,255,255,.22)';ctx.lineWidth=2.2;ctx.lineCap='round';for(let k=0;k<2;k++){const ph=clock*1.6+k*2+i;ctx.globalAlpha=.5+.5*Math.sin(ph);ctx.beginPath();ctx.moveTo(x-6+k*12,y0);ctx.bezierCurveTo(x-12+k*12+Math.sin(ph)*5,y0-12,x+Math.sin(ph+1)*6+k*6,y0-22,x-4+k*10,y0-34);ctx.stroke()}ctx.globalAlpha=1}}
function cloudSpr(){return spr('cloud',90,40,g=>{for(const[a,b,r]of[[22,24,14],[42,18,18],[62,24,13],[40,28,14]]){const gr=g.createRadialGradient(a,b-3,2,a,b,r);gr.addColorStop(0,'rgba(255,255,255,.95)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.beginPath();g.arc(a,b,r,0,7);g.fill()}})}
function clouds(){const a=curTh.cl||.8;ctx.globalAlpha=a*.8;for(let i=0;i<3;i++){const x=((clock*(5+i*2)+i*160)%(W+120))-60;blit(cloudSpr(),x,95+i*28,.7+i*.15)}ctx.globalAlpha=1}
'''
simit_extra += r'''
function prebake(){let i=0;const f=()=>{if(i<KIND.length){try{ringBake(i)}catch(e){}i++;setTimeout(f,40)}};setTimeout(f,300)}
setTimeout(prebake,1900);addEventListener('resize',()=>setTimeout(prebake,500));
'''

# ---- Art pass 2026-12-20: richer backgrounds ----
simit_extra += r'''
function tileMotif(g,x,y,s,A,B,C){
  g.save();g.translate(x+s/2,y+s/2);
  g.fillStyle=A;for(let k=0;k<4;k++){g.save();g.rotate(k*Math.PI/2);g.beginPath();g.moveTo(0,-2);g.bezierCurveTo(s*.16,-s*.12,s*.12,-s*.34,0,-s*.38);g.bezierCurveTo(-s*.12,-s*.34,-s*.16,-s*.12,0,-2);g.fill();g.restore()}
  g.fillStyle=B;g.beginPath();g.arc(0,0,s*.09,0,7);g.fill();g.fillStyle=C;g.beginPath();g.arc(0,0,s*.04,0,7);g.fill();
  g.fillStyle=B;for(const[cx,cy]of[[-1,-1],[1,-1],[1,1],[-1,1]]){g.beginPath();g.arc(cx*s/2,cy*s/2,s*.17,0,7);g.fill()}
  g.restore()}
function simBack(g,T){
  const rows=[...new Set(py)].sort((a,b)=>a-b),last=rows.length?rows[rows.length-1]:575,first=rows.length?rows[0]:575;
  const wa=mix(T.wood[0],'w',.72),wb=mix(T.wood[1],'w',.6);
  /* plaster back wall */
  let gr=g.createLinearGradient(0,262,0,H);gr.addColorStop(0,'#f3e7cf');gr.addColorStop(1,'#e3cfab');g.fillStyle=gr;g.fillRect(0,262,W,H-262);
  g.globalAlpha=.10;g.fillStyle=T.wood[0];g.fillRect(0,262,W,H-262);g.globalAlpha=1;
  for(let i=0;i<900;i++){g.fillStyle=Math.random()<.5?'rgba(255,255,255,.09)':'rgba(120,80,40,.06)';g.fillRect(Math.random()*W,262+Math.random()*(H-262),1.4,1.4)}
  /* Iznik tile wainscot */
  const ty=Math.min(first-150,last-170),S=40,y0=Math.max(300,Math.round(ty/S)*S-S/2+ (ty%S));
  const tTop=Math.max(330,Math.min(first-110,H-120));
  g.save();g.beginPath();g.rect(0,tTop,W,last+30-tTop);g.clip();
  for(let y=tTop;y<last+30;y+=S)for(let x=0;x<W;x+=S){
    let tg=g.createLinearGradient(x,y,x+S,y+S);tg.addColorStop(0,'#fbf8f1');tg.addColorStop(1,'#e8e0cf');g.fillStyle=tg;g.fillRect(x,y,S,S);
    tileMotif(g,x,y,S,'rgba(38,84,168,.24)','rgba(36,150,150,.20)','rgba(214,72,58,.32)');
    g.fillStyle='rgba(255,255,255,.55)';g.fillRect(x+3,y+3,S*.45,1.4);
    g.fillStyle='rgba(120,100,70,.35)';g.fillRect(x,y,S,1);g.fillRect(x,y,1,S)}
  const vg=g.createLinearGradient(0,tTop,0,last+30);vg.addColorStop(0,'rgba(90,50,20,0)');vg.addColorStop(1,'rgba(90,50,20,.22)');g.fillStyle=vg;g.fillRect(0,tTop,W,last+30-tTop);
  g.restore();
  /* cobalt border band on top of tiles */
  gr=g.createLinearGradient(0,tTop-14,0,tTop+2);gr.addColorStop(0,'#2f5fb4');gr.addColorStop(1,'#1d3f82');g.fillStyle=gr;g.fillRect(0,tTop-14,W,16);
  g.fillStyle='rgba(255,255,255,.85)';for(let x=10;x<W;x+=20){g.beginPath();g.moveTo(x,tTop-11);g.lineTo(x+5,tTop-6);g.lineTo(x,tTop-1);g.lineTo(x-5,tTop-6);g.fill()}
  g.fillStyle='#e9c46a';g.fillRect(0,tTop-15,W,1.6);g.fillRect(0,tTop+1.5,W,1.6);
  /* warm lamp glow + pendant lamps */
  g.save();g.globalCompositeOperation='lighter';for(const lx of[W*.22,W*.78]){const lg=g.createRadialGradient(lx,300,4,lx,330,200);lg.addColorStop(0,'rgba(255,200,120,.30)');lg.addColorStop(1,'rgba(255,200,120,0)');g.fillStyle=lg;g.fillRect(lx-210,262,420,300)}g.restore();
  for(const lx of[W*.22,W*.78]){g.strokeStyle='rgba(40,25,10,.8)';g.lineWidth=1.4;g.beginPath();g.moveTo(lx,262);g.lineTo(lx,280);g.stroke();
    let cg=g.createLinearGradient(lx-12,0,lx+12,0);cg.addColorStop(0,'#7a4318');cg.addColorStop(.45,'#e3a25a');cg.addColorStop(1,'#6a3812');g.fillStyle=cg;g.beginPath();g.moveTo(lx-4,280);g.lineTo(lx+4,280);g.lineTo(lx+13,294);g.lineTo(lx-13,294);g.closePath();g.fill();
    const bg2=g.createRadialGradient(lx,296,1,lx,296,9);bg2.addColorStop(0,'#fff8de');bg2.addColorStop(1,'rgba(255,220,140,0)');g.fillStyle=bg2;g.beginPath();g.arc(lx,296,9,0,7);g.fill()}
  /* wall shelf with tea set + nazar */
  const sy=Math.round((288+tTop-16)/2)+18;if(tTop-sy>40){
    g.fillStyle='rgba(60,30,10,.18)';g.fillRect(30,sy+6,W-60,8);
    let sg2=g.createLinearGradient(0,sy-4,0,sy+6);sg2.addColorStop(0,mix(T.wood[0],'w',.3));sg2.addColorStop(1,T.wood[1]);g.fillStyle=sg2;rrg(g,26,sy-4,W-52,10,3);g.fill();
    for(const bx of[60,W-60]){g.fillStyle=T.wood[1];g.beginPath();g.moveTo(bx-6,sy+6);g.lineTo(bx+6,sy+6);g.lineTo(bx,sy+20);g.fill()}
    const glass=(x)=>{g.fillStyle='rgba(150,40,20,.85)';g.beginPath();g.moveTo(x-6,sy-20);g.quadraticCurveTo(x-2,sy-13,x-5,sy-5);g.lineTo(x+5,sy-5);g.quadraticCurveTo(x+2,sy-13,x+6,sy-20);g.fill();g.fillStyle='rgba(255,255,255,.55)';g.fillRect(x-4.5,sy-23,9,3);g.fillStyle='#e9c46a';g.fillRect(x-7,sy-6,14,2)};
    for(const x of[48,64,80])glass(x);
    /* double teapot */
    const tx=W-82;let cg=g.createRadialGradient(tx-6,sy-22,2,tx,sy-16,16);cg.addColorStop(0,'#f2b27a');cg.addColorStop(1,'#8a4418');g.fillStyle=cg;g.beginPath();g.ellipse(tx,sy-14,14,10,0,0,7);g.fill();
    g.beginPath();g.ellipse(tx,sy-30,9,7,0,0,7);g.fill();g.strokeStyle='#6a3410';g.lineWidth=2;g.beginPath();g.moveTo(tx+12,sy-16);g.quadraticCurveTo(tx+22,sy-18,tx+24,sy-26);g.stroke();
    g.fillStyle='#3a1c08';g.beginPath();g.arc(tx,sy-38,2.4,0,7);g.fill();
    /* jars */
    for(const[x,c]of[[W/2-60,'#d9a55a'],[W/2+60,'#c7863a']]){g.fillStyle='rgba(255,255,255,.35)';rrg(g,x-9,sy-26,18,22,4);g.fill();g.fillStyle=c;rrg(g,x-8,sy-17,16,12,3);g.fill();g.fillStyle=T.wood[1];g.fillRect(x-8,sy-30,16,5);g.fillStyle='rgba(255,255,255,.5)';g.fillRect(x-6,sy-24,2,14)}
    /* nazar boncugu */
    const nx=W/2,ny=sy-34;g.strokeStyle='rgba(60,30,10,.6)';g.lineWidth=1;g.beginPath();g.moveTo(nx,262+12);g.lineTo(nx,ny-14);g.stroke();
    for(const[r,c]of[[14,'#1f4fa8'],[9.5,'#ffffff'],[6.5,'#7fc4ee'],[3.3,'#0d1530']]){g.fillStyle=c;g.beginPath();g.arc(nx,ny,r,0,7);g.fill()}
    g.fillStyle='rgba(255,255,255,.7)';g.beginPath();g.arc(nx-4,ny-6,2.2,0,7);g.fill();
    g.fillStyle='#c0392b';for(const d of[-4,0,4]){g.beginPath();g.arc(nx+d,ny+18,1.8,0,7);g.fill()}
  }
  /* counter-top beam at window line */
  gr=g.createLinearGradient(0,262,0,276);gr.addColorStop(0,mix(T.wood[0],'w',.35));gr.addColorStop(1,T.wood[1]);g.fillStyle=gr;g.fillRect(0,262,W,12);g.fillStyle='rgba(255,240,210,.45)';g.fillRect(0,262,W,1.4);
  /* cart front panel below the last shelf */
  const cy=last+30;if(cy<H){gr=g.createLinearGradient(0,cy,0,H);gr.addColorStop(0,mix(T.wood[1],'w',.12));gr.addColorStop(1,mix(T.wood[1],'b',.25));g.fillStyle=gr;g.fillRect(0,cy,W,H-cy);
    g.strokeStyle='rgba(50,25,8,.25)';g.lineWidth=.8;for(let i=0;i<26;i++){const yy=cy+6+Math.random()*(H-cy-10),x0=Math.random()*W;g.beginPath();g.moveTo(x0,yy);g.bezierCurveTo(x0+50,yy-3,x0+100,yy+3,x0+160,yy);g.stroke()}
    const ph=Math.min(H-cy-26,150);if(ph>40){for(const[x,w]of[[14,W/2-30],[W/2+16,W/2-30]]){const yy=cy+14;g.fillStyle='rgba(0,0,0,.18)';rrg(g,x,yy,w,ph,10);g.fill();g.strokeStyle='rgba(255,230,190,.22)';g.lineWidth=1.5;rrg(g,x+1,yy+1,w-2,ph-2,9);g.stroke();g.strokeStyle='rgba(0,0,0,.25)';g.lineWidth=1;rrg(g,x+7,yy+7,w-14,ph-14,6);g.stroke()}
      const mx=W/2,my=cy+14+ph/2;g.fillStyle=mix(T.wood[1],'b',.3);g.beginPath();g.arc(mx,my,28,0,7);g.fill();const rg=g.createLinearGradient(0,my-26,0,my+26);rg.addColorStop(0,'#f2cf74');rg.addColorStop(1,'#9b6a1c');g.strokeStyle=rg;g.lineWidth=4;g.beginPath();g.arc(mx,my,26,0,7);g.stroke();
      const sg=g.createRadialGradient(mx-5,my-6,2,mx,my,17);sg.addColorStop(0,'#e7a35a');sg.addColorStop(1,'#8a4a1c');g.fillStyle=sg;g.beginPath();g.arc(mx,my,17,0,7);g.arc(mx,my,7,0,7,true);g.fill('evenodd');
      g.fillStyle='#f6e6c0';for(let k=0;k<22;k++){const a=k*2.4,r=9.5+(k*7%5)*1.3;g.beginPath();g.ellipse(mx+Math.cos(a)*r,my+Math.sin(a)*r,1.3,.8,a,0,7);g.fill()}
      for(const[x,yy]of[[22,cy+22],[W-22,cy+22],[22,cy+ph+6],[W-22,cy+ph+6]]){const kg=g.createRadialGradient(x-1,yy-1,.5,x,yy,3.4);kg.addColorStop(0,'#fff2c2');kg.addColorStop(1,'#8a6420');g.fillStyle=kg;g.beginPath();g.arc(x,yy,3.2,0,7);g.fill()}}
    gr=g.createLinearGradient(0,cy,0,cy+16);gr.addColorStop(0,'rgba(0,0,0,.35)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(0,cy,W,16)}
}
'''
cay_extra += r'''
function cayCloth(g,T){
  /* soft fabric folds + weave + scalloped lace hem */
  for(let k=0;k<5;k++){const x=k*95-40+Math.random()*30,gr=g.createLinearGradient(x,0,x+80,0);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(.5,'rgba(0,0,0,.09)');gr.addColorStop(1,'rgba(255,255,255,.05)');g.fillStyle=gr;g.save();g.translate(x,0);g.transform(1,0,.12,1,0,0);g.fillRect(0,0,80,436);g.restore()}
  for(let y=0;y<436;y+=3){g.fillStyle=y%6?'rgba(255,255,255,.035)':'rgba(0,0,0,.04)';g.fillRect(0,y,W,1)}
  for(let x=0;x<W;x+=3){g.fillStyle='rgba(0,0,0,.025)';g.fillRect(x,0,1,436)}
  g.fillStyle='rgba(255,255,255,.92)';for(let x=-6;x<W+12;x+=16){g.beginPath();g.arc(x+8,427,8.5,0,Math.PI);g.fill()}
  g.fillStyle='rgba(255,255,255,.92)';g.fillRect(0,420,W,7);
  g.fillStyle='rgba(180,160,130,.55)';for(let x=-6;x<W+12;x+=16){g.beginPath();g.arc(x+8,429,2.2,0,7);g.fill();g.fillRect(x+2,422,1.2,4)}
  const sh=g.createLinearGradient(0,420,0,436);sh.addColorStop(0,'rgba(0,0,0,0)');sh.addColorStop(1,'rgba(0,0,0,.18)');g.fillStyle=sh;g.fillRect(0,428,W,8);
}
function cayTiles(g,y0,y1){
  const S=33;g.save();g.beginPath();g.rect(0,y0,W,y1-y0);g.clip();
  for(let y=y0-4;y<y1;y+=S)for(let x=-((y/S|0)%2)*S/2;x<W;x+=S){
    const tg=g.createLinearGradient(x,y,x,y+S);tg.addColorStop(0,'#1f5360');tg.addColorStop(1,'#163f4a');g.fillStyle=tg;g.fillRect(x,y,S,S);
    g.save();g.translate(x+S/2,y+S/2);g.fillStyle='rgba(240,220,170,.28)';for(let k=0;k<4;k++){g.rotate(Math.PI/2);g.beginPath();g.ellipse(0,-S*.2,S*.08,S*.2,0,0,7);g.fill()}g.fillStyle='rgba(200,70,55,.55)';g.beginPath();g.arc(0,0,S*.09,0,7);g.fill();g.restore();
    g.fillStyle='rgba(0,0,0,.35)';g.fillRect(x,y,S,1.2);g.fillRect(x,y,1.2,S);g.fillStyle='rgba(255,255,255,.08)';g.fillRect(x+2,y+2,S*.5,1)}
  const dk=g.createLinearGradient(0,y0,0,y1);dk.addColorStop(0,'rgba(0,0,0,.35)');dk.addColorStop(.5,'rgba(0,0,0,.15)');dk.addColorStop(1,'rgba(0,0,0,.4)');g.fillStyle=dk;g.fillRect(0,y0,W,y1-y0);
  g.restore()}
function cayCab(g,T){
  const y0=512;let gr=g.createLinearGradient(0,y0,0,H);gr.addColorStop(0,mix(T.wood[1],'b',.15));gr.addColorStop(1,mix(T.wood[0],'b',.45));g.fillStyle=gr;g.fillRect(0,y0,W,H-y0);
  g.strokeStyle='rgba(0,0,0,.22)';g.lineWidth=.8;for(let i=0;i<40;i++){const x=Math.random()*W,yy=y0+Math.random()*(H-y0);g.beginPath();g.moveTo(x,yy);g.bezierCurveTo(x+3,yy+30,x-3,yy+60,x+1,yy+90);g.stroke()}
  const n=cols.length,cw=W/n;
  for(let i=0;i<n;i++){const x=i*cw+5,w=cw-10,yy=y0+10,h=H-yy-10;
    g.fillStyle='rgba(0,0,0,.38)';rrg(g,x,yy,w,h,12);g.fill();
    const ig=g.createLinearGradient(0,yy,0,yy+h);ig.addColorStop(0,mix(T.wood[1],'b',.35));ig.addColorStop(1,mix(T.wood[0],'b',.6));g.fillStyle=ig;rrg(g,x+3,yy+3,w-6,h-6,10);g.fill();
    const lg=g.createRadialGradient(x+w/2,yy+6,4,x+w/2,yy+40,w*.9);lg.addColorStop(0,'rgba(255,200,120,.22)');lg.addColorStop(1,'rgba(255,200,120,0)');g.fillStyle=lg;rrg(g,x+3,yy+3,w-6,h-6,10);g.fill();
    g.strokeStyle='rgba(255,225,180,.16)';g.lineWidth=1.2;rrg(g,x+.6,yy+.6,w-1.2,h-1.2,12);g.stroke()}
  gr=g.createLinearGradient(0,y0-2,0,y0+6);gr.addColorStop(0,'#f3d27a');gr.addColorStop(.5,'#b9852c');gr.addColorStop(1,'#6e4a14');g.fillStyle=gr;g.fillRect(0,y0-2,W,7);
  g.fillStyle='rgba(255,250,220,.6)';g.fillRect(0,y0-1.5,W,1);
}
'''
inecek_extra += r'''
function streetDeco(g,T){
  /* mottled paving + a park strip at the bottom edge */
  for(let i=0;i<60;i++){const x=Math.random()*W,y=596+Math.random()*(H-596);g.fillStyle=Math.random()<.5?'rgba(0,0,0,.05)':'rgba(255,255,255,.06)';g.fillRect(Math.round(x/44)*44-21,Math.round((y-592)/30)*30+593,42,28)}
  const by=H-62;if(by<700)return;
  let gr=g.createLinearGradient(0,by,0,by+10);gr.addColorStop(0,'#cfc7b6');gr.addColorStop(1,'#8d8574');g.fillStyle=gr;g.fillRect(0,by,W,10);
  gr=g.createLinearGradient(0,by+10,0,H);gr.addColorStop(0,'#4f8a3a');gr.addColorStop(1,'#2f5d24');g.fillStyle=gr;g.fillRect(0,by+10,W,H-by-10);
  for(let i=0;i<500;i++){g.fillStyle=Math.random()<.5?'rgba(160,220,110,.35)':'rgba(20,60,15,.3)';g.fillRect(Math.random()*W,by+12+Math.random()*(H-by-12),1.2,2.4)}
  const tree=(x,s)=>{g.fillStyle='rgba(0,0,0,.25)';g.beginPath();g.ellipse(x+6,by+40,26*s,8*s,0,0,7);g.fill();
    for(const[dx,dy,r,c]of[[-14,-6,18,'#2f6b2a'],[12,-8,19,'#2f6b2a'],[0,-20,22,'#3d8236'],[-6,-14,14,'#4f9a43'],[8,-24,11,'#6db55a']]){g.fillStyle=c;g.beginPath();g.arc(x+dx*s,by+28+dy*s,r*s,0,7);g.fill()}};
  const bench=(x)=>{g.fillStyle='rgba(0,0,0,.25)';g.fillRect(x-24,by+38,52,5);g.fillStyle='#2b2b2b';g.fillRect(x-20,by+26,3,14);g.fillRect(x+18,by+26,3,14);
    for(const[yy,c]of[[by+14,'#a8662c'],[by+20,'#c47c38'],[by+27,'#b8722f']]){g.fillStyle=c;rrg(g,x-25,yy,52,5,2);g.fill()}};
  const lamp=(x)=>{g.fillStyle='#22262d';g.fillRect(x-2,by-48,4,88);g.fillRect(x-6,by+36,12,5);g.beginPath();g.moveTo(x-9,by-48);g.lineTo(x+9,by-48);g.lineTo(x+5,by-60);g.lineTo(x-5,by-60);g.fill();
    const lg=g.createRadialGradient(x,by-50,1,x,by-50,22);lg.addColorStop(0,'rgba(255,230,150,.9)');lg.addColorStop(1,'rgba(255,230,150,0)');g.fillStyle=lg;g.beginPath();g.arc(x,by-50,22,0,7);g.fill()};
  tree(40,1);tree(W-44,1.1);bench(W/2-70);bench(W/2+70);lamp(W/2);tree(W/2-150<0?20:W/2-150,.7);
  gr=g.createLinearGradient(0,by-10,0,by);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(0,0,0,.12)');g.fillStyle=gr;g.fillRect(0,by-10,W,10);
}
'''
