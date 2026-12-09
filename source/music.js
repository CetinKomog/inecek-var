/* ===== generative music: one local-flavoured tune per city, built from WebAudio oscillators ===== */
const MUSIC={
 map:{bpm:84,root:57,sc:[0,2,4,7,9],prog:[0,3,4,3],lead:'triangle',lf:1600,drum:'calm',seed:11},
 istanbul:{bpm:100,root:57,sc:[0,1,4,5,7,8,10],prog:[0,3,4,0],lead:'sawtooth',lf:1900,drum:'maqsum',seed:3},
 ankara:{bpm:132,root:60,sc:[0,2,4,5,7,9,10],prog:[0,3,4,0],lead:'square',lf:2400,drum:'oyun',seed:7},
 izmir:{bpm:76,root:55,sc:[0,2,3,5,7,8,10],prog:[0,5,3,4],lead:'sawtooth',lf:1500,drum:'zeybek',seed:5},
 antalya:{bpm:112,root:62,sc:[0,2,4,7,9],prog:[0,4,5,3],lead:'triangle',lf:2600,drum:'pop',seed:9},
 trabzon:{bpm:150,root:64,sc:[0,1,3,5,7,8,10],prog:[0,6,5,0],lead:'square',lf:3200,drum:'horon',seed:13},
 rize:{bpm:144,root:62,sc:[0,2,3,5,7,9,10],prog:[0,3,6,0],lead:'square',lf:3000,drum:'horon',seed:17},
 kapadokya:{bpm:70,root:53,sc:[0,1,3,5,7,8,10],prog:[0,5,6,0],lead:'sine',lf:1200,drum:'calm',seed:19,vib:true},
 bursa:{bpm:92,root:57,sc:[0,1,3,5,7,8,10],prog:[0,3,6,4],lead:'triangle',lf:1800,drum:'maqsum',seed:23},
 event:{bpm:124,root:60,sc:[0,2,4,5,7,9,11],prog:[0,5,3,4],lead:'square',lf:2600,drum:'pop',seed:29}
};
let MG=null,musTimer=null,musDef=null,musKey='',musStep=0,musNext=0,noiseBuf=null,melody=[];
save.music=save.music!==false;
const mtof=m=>440*Math.pow(2,(m-69)/12);
function musInit(){
  if(!AC||MG)return;MG=AC.createGain();MG.gain.value=0;
  const lp=AC.createBiquadFilter();lp.type='lowpass';lp.frequency.value=4200;MG.connect(lp).connect(AC.destination);
  noiseBuf=AC.createBuffer(1,Math.floor(AC.sampleRate*.25),AC.sampleRate);const d=noiseBuf.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;
}
function rng(seed){let s=seed*9301+49297;return()=>(s=(s*9301+49297)%233280)/233280}
function makeMelody(def){
  const r=rng(def.seed),m=[];let deg=r()*4|0;
  for(let i=0;i<32;i++){const strong=i%4===0;if(strong||r()<.45){deg+=Math.round((r()-.5)*4);deg=Math.max(-2,Math.min(9,deg));m.push(deg)}else m.push(null)}
  for(let i=16;i<32;i++)if(r()<.5)m[i]=m[i-16];
  m[30]=null;m[31]=null;m[28]=0;return m;
}
function nt(t,f,dur,type,vol,att,filt,vib){
  const o=AC.createOscillator(),g=AC.createGain();o.type=type;o.frequency.setValueAtTime(f,t);
  if(vib){const l=AC.createOscillator(),lg=AC.createGain();l.frequency.value=5.5;lg.gain.value=f*.012;l.connect(lg).connect(o.frequency);l.start(t);l.stop(t+dur+.05)}
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(vol,t+att);g.gain.exponentialRampToValueAtTime(.0001,t+dur);
  let n=o;if(filt){const f2=AC.createBiquadFilter();f2.type='lowpass';f2.frequency.value=filt;f2.Q.value=2;o.connect(f2);n=f2}
  n.connect(g).connect(MG);o.start(t);o.stop(t+dur+.05);
}
function perc(t,kind,vol){
  if(kind==='dum'||kind==='kick'){const o=AC.createOscillator(),g=AC.createGain();o.frequency.setValueAtTime(kind==='dum'?150:110,t);o.frequency.exponentialRampToValueAtTime(45,t+.13);g.gain.setValueAtTime(vol,t);g.gain.exponentialRampToValueAtTime(.0001,t+.2);o.connect(g).connect(MG);o.start(t);o.stop(t+.22);return}
  const s=AC.createBufferSource();s.buffer=noiseBuf;const f=AC.createBiquadFilter();
  if(kind==='tek'){f.type='bandpass';f.frequency.value=2600;f.Q.value=3}else if(kind==='clap'){f.type='bandpass';f.frequency.value=1400;f.Q.value=.8}else{f.type='highpass';f.frequency.value=7500}
  const g=AC.createGain(),d=kind==='hat'?.04:kind==='tek'?.07:.12;g.gain.setValueAtTime(vol,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);s.connect(f).connect(g).connect(MG);s.start(t);s.stop(t+d+.02);
}
const DRUMS={
 maqsum:{dum:[0,8],tek:[2,6,12],hat:[]},oyun:{dum:[0,6,8],tek:[2,4,10,12,14],hat:[]},zeybek:{dum:[0],tek:[6,10],hat:[]},
 pop:{kick:[0,8],clap:[4,12],hat:[2,6,10,14]},horon:{dum:[0,4,8,12],tek:[2,6,10,14],hat:[]},calm:{hat:[8]}
};
function scaleNote(def,deg,oct=0){const L=def.sc.length,o=Math.floor(deg/L),i=((deg%L)+L)%L;return def.root+def.sc[i]+12*(o+oct)}
function musTick(){
  if(!AC||!MG||!musDef)return;const def=musDef,stepDur=60/def.bpm/4;
  while(musNext<AC.currentTime+.15){
    const t=Math.max(musNext,AC.currentTime+.01),s=musStep%16,bar=Math.floor(musStep/16)%def.prog.length,ch=def.prog[bar];
    if(s===0){[0,2,4].forEach(k=>nt(t,mtof(scaleNote(def,ch+k,-1)),stepDur*15,'triangle',.022,.25,900))}
    if(s===0||s===8||(def.drum==='pop'&&s===10)||(def.drum==='oyun'&&s===6))nt(t,mtof(scaleNote(def,ch,-2)),stepDur*(def.drum==='calm'?7:3),'triangle',.09,.01,600);
    const m=melody[musStep%32];if(m!==null&&m!==undefined)nt(t,mtof(scaleNote(def,m+ch*0,0)),stepDur*(def.drum==='calm'?3.5:1.8),def.lead,def.lead==='square'?.032:.05,.006,def.lf,def.vib);
    const D=DRUMS[def.drum]||{};for(const k in D)if(D[k].includes(s))perc(t,k,k==='hat'?.05:k==='tek'||k==='clap'?.09:.22);
    musNext=t+stepDur;musStep++;
  }
}
function musPlay(key){
  if(!AC)return;musInit();if(!MG)return;
  const want=save.music&&!save.mute?.42:0;
  if(key===musKey){MG.gain.setTargetAtTime(want,AC.currentTime,.3);return}
  musKey=key;const def=MUSIC[key]||MUSIC.map;
  MG.gain.setTargetAtTime(0,AC.currentTime,.12);
  setTimeout(()=>{musDef=def;melody=makeMelody(def);musStep=0;musNext=AC.currentTime+.05;MG.gain.setTargetAtTime(save.music&&!save.mute?.42:0,AC.currentTime,.4)},350);
  if(!musTimer)musTimer=setInterval(musTick,40);
}
function musVol(){if(MG&&AC)MG.gain.setTargetAtTime(save.music&&!save.mute?.42:0,AC.currentTime,.2)}
document.addEventListener('visibilitychange',()=>{if(!AC)return;if(document.hidden)AC.suspend();else AC.resume()});

/* ===== city backdrops & weather (shared by the three games) ===== */
let curTh=null,WX=[],wxLast=performance.now();
function skyline(g,id,x0,y0,w,h,col,acc){
  g.save();g.translate(x0,y0);g.scale(w/400,h/100);g.fillStyle=col;g.beginPath();
  const R=(x,y,ww,hh)=>g.rect(x,y,ww,hh),D=(x,y,r)=>{g.moveTo(x-r,y);g.arc(x,y,r,Math.PI,0)},M=(x,y,ww,hh)=>{g.rect(x-ww/2,y-hh,ww,hh);g.moveTo(x-ww/2-1,y-hh);g.lineTo(x,y-hh-ww*2.5);g.lineTo(x+ww/2+1,y-hh)};
  if(id==='istanbul'){R(0,92,400,8);D(150,92,28);D(122,92,12);D(178,92,12);M(108,92,4,44);M(192,92,4,44);D(262,92,14);M(244,92,3.5,34);M(280,92,3.5,34);R(336,52,16,48);g.moveTo(332,54);g.lineTo(344,26);g.lineTo(356,54)}
  else if(id==='ankara'){R(0,90,400,10);g.moveTo(40,100);g.quadraticCurveTo(110,58,190,100);R(92,70,64,14);for(let i=0;i<9;i++)R(94+i*7,72,3,14);R(88,66,72,5);R(290,30,8,70);g.moveTo(294,34);g.arc(294,24,11,0,7);R(286,40,16,4);for(const[x,hh]of[[200,22],[222,30],[244,18],[330,26],[352,34],[374,20]])R(x,100-hh,18,hh)}
  else if(id==='izmir'){R(0,94,400,6);g.moveTo(0,94);g.quadraticCurveTo(70,60,150,94);R(190,40,18,60);R(186,58,26,6);R(186,36,26,6);g.moveTo(186,36);g.lineTo(199,16);g.lineTo(212,36);for(const x of[120,260,300,350]){R(x-1.5,58,3,42);for(let a=0;a<6;a++){const an=-2.6+a*.45;g.moveTo(x,58);g.quadraticCurveTo(x+Math.cos(an)*12,58+Math.sin(an)*12-6,x+Math.cos(an)*22,58+Math.sin(an)*22+4)}}}
  else if(id==='antalya'){g.moveTo(0,100);let p=[[0,70],[40,48],[70,62],[110,34],[150,58],[200,40],[240,60],[290,30],[330,56],[370,42],[400,60],[400,100]];p.forEach(([x,y])=>g.lineTo(x,y));g.closePath();g.moveTo(180,100);R(176,40,12,60);g.moveTo(174,42);g.lineTo(182,22);g.lineTo(190,42);R(150,82,70,18);D(165,82,9)}
  else if(id==='trabzon'||id==='rize'){g.moveTo(0,100);g.lineTo(0,40);g.quadraticCurveTo(80,10,160,50);g.quadraticCurveTo(230,80,290,36);g.quadraticCurveTo(350,14,400,44);g.lineTo(400,100);g.closePath()}
  else if(id==='kapadokya'){R(0,92,400,8);for(const[x,hh,ww]of[[40,46,22],[80,62,26],[120,40,20],[250,56,24],[290,70,28],[340,44,20],[372,52,22]]){g.moveTo(x-ww/2,100);g.quadraticCurveTo(x-ww*.35,100-hh*.6,x-4,100-hh);g.lineTo(x+4,100-hh);g.quadraticCurveTo(x+ww*.35,100-hh*.6,x+ww/2,100);g.moveTo(x-9,100-hh+2);g.ellipse(x,100-hh,9,4,0,0,7)}}
  else if(id==='bursa'){g.moveTo(0,100);g.lineTo(0,70);g.lineTo(120,30);g.lineTo(170,14);g.lineTo(230,32);g.lineTo(400,66);g.lineTo(400,100);g.closePath();for(let i=0;i<5;i++)D(150+i*22,96,10);M(130,96,4,36);M(270,96,4,36)}
  g.fill();
  if(acc){g.fillStyle=acc;
    if(id==='bursa'){g.beginPath();g.moveTo(120,30);g.lineTo(170,14);g.lineTo(230,32);g.lineTo(200,30);g.lineTo(172,36);g.lineTo(150,28);g.closePath();g.fill()}
    if(id==='trabzon'||id==='rize'){for(let i=0;i<(id==='rize'?14:7);i++){const x=20+i*(id==='rize'?28:54),y=60+Math.sin(i*1.3)*14;if(id==='rize'){g.fillRect(x-14,y,28,2.2);g.fillRect(x-12,y+7,24,2.2)}else{g.fillRect(x,y,9,7);g.beginPath();g.moveTo(x-1,y);g.lineTo(x+4.5,y-5);g.lineTo(x+10,y);g.fill()}}}
    if(id==='kapadokya'){for(const[x,y,c]of[[120,22,'#e8423b'],[200,12,'#f5c518'],[330,26,'#2f7de1']]){g.fillStyle=c;g.beginPath();g.ellipse(x,y,9,11,0,0,7);g.fill();g.fillStyle='#5a3418';g.fillRect(x-3,y+12,6,4)}}
    if(id==='ankara'){g.beginPath();g.arc(294,24,4,0,7);g.fill()}
  }
  g.restore();
}
function weather(){
  const t=curTh;if(!t)return;const now=performance.now(),dt=Math.min(.05,(now-wxLast)/1000);wxLast=now;
  if(t.tint){ctx.fillStyle=t.tint;ctx.fillRect(0,0,W,H)}
  const k=t.wx,n={rain:80,snow:60,petal:24,leaf:20,dust:26,lantern:14}[k]||0;
  while(WX.length<n)WX.push({x:Math.random()*W,y:Math.random()*H,v:.6+Math.random()*.8,s:Math.random()*6.28});if(WX.length>n)WX.length=n;
  if(!n)return;
  if(k==='rain'){ctx.strokeStyle='rgba(200,220,255,.35)';ctx.lineWidth=1.2;ctx.beginPath();for(const p of WX){p.y+=dt*620*p.v;p.x-=dt*90*p.v;if(p.y>H){p.y=-10;p.x=Math.random()*(W+60)}ctx.moveTo(p.x,p.y);ctx.lineTo(p.x+3,p.y-13)}ctx.stroke()}
  else{for(const p of WX){p.s+=dt*2;
    if(k==='snow'){p.y+=dt*48*p.v;p.x+=Math.sin(p.s)*dt*18;ctx.fillStyle='rgba(255,255,255,.85)';ctx.beginPath();ctx.arc(p.x,p.y,1.2+p.v*1.6,0,7);ctx.fill()}
    else if(k==='petal'||k==='leaf'){p.y+=dt*40*p.v;p.x+=Math.sin(p.s)*dt*40;ctx.save();ctx.translate(p.x,p.y);ctx.rotate(p.s);ctx.fillStyle=k==='petal'?'rgba(255,150,190,.85)':'rgba(230,140,40,.85)';ctx.beginPath();ctx.ellipse(0,0,4,2,0,0,7);ctx.fill();ctx.restore()}
    else if(k==='dust'){p.y-=dt*10*p.v;p.x+=Math.sin(p.s)*dt*12;ctx.fillStyle='rgba(255,235,180,.35)';ctx.beginPath();ctx.arc(p.x,p.y,1.4*p.v,0,7);ctx.fill()}
    else if(k==='lantern'){p.y-=dt*14*p.v;ctx.fillStyle='rgba(255,190,90,'+(.25+Math.sin(p.s*2)*.15)+')';ctx.beginPath();ctx.arc(p.x,p.y,2.2+p.v,0,7);ctx.fill()}
    if(p.y>H+10){p.y=-10;p.x=Math.random()*W}if(p.y<-12){p.y=H+8;p.x=Math.random()*W}}}
}
