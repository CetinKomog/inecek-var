/* ===== juice: layered synth SFX, chained pitch, hit-stop, screen shake, coin count-up; perf: adaptive DPR ===== */
let SFXO=null,NZB=null;
function sfxOut(){if(!AC)return null;if(!SFXO){const comp=AC.createDynamicsCompressor();comp.threshold.value=-16;comp.ratio.value=4;comp.attack.value=.003;comp.release.value=.15;comp.connect(AC.destination);
  SFXO=AC.createGain();SFXO.gain.value=1;SFXO.connect(comp);
  const dl=AC.createDelay(.5),fb=AC.createGain(),lp=AC.createBiquadFilter(),wet=AC.createGain();dl.delayTime.value=.085;fb.gain.value=.3;lp.type='lowpass';lp.frequency.value=2400;wet.gain.value=.2;
  SFXO.connect(dl);dl.connect(lp);lp.connect(fb);fb.connect(dl);lp.connect(wet);wet.connect(comp);
  NZB=AC.createBuffer(1,Math.floor(AC.sampleRate*.6),AC.sampleRate);const a=NZB.getChannelData(0);for(let i=0;i<a.length;i++)a[i]=Math.random()*2-1}
  return SFXO}
function tone(f,d,o={}){const out=sfxOut();if(!out||save.mute)return;const{type='sine',v=.1,slide=1,delay=0,att=.004,harm=0,lp=0,det=0}=o,t=AC.currentTime+delay,g=AC.createGain();
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+att);g.gain.exponentialRampToValueAtTime(.0001,t+d);let dst=g;
  if(lp){const fl=AC.createBiquadFilter();fl.type='lowpass';fl.frequency.value=lp;g.connect(fl);fl.connect(out)}else g.connect(out);
  const mk=(fr,vv,ty)=>{const os=AC.createOscillator();os.type=ty;os.frequency.setValueAtTime(fr,t);if(slide!==1)os.frequency.exponentialRampToValueAtTime(fr*slide,t+d*.8);if(det)os.detune.value=det;
    if(vv!==1){const gg=AC.createGain();gg.gain.value=vv;os.connect(gg);gg.connect(dst)}else os.connect(dst);os.start(t);os.stop(t+d+.05)};
  mk(f,1,type);if(harm)mk(f*2,harm,'sine')}
function noise(d,o={}){const out=sfxOut();if(!out||save.mute)return;const{v=.06,f0=800,f1=3000,q=1.2,delay=0,ty='bandpass'}=o,t=AC.currentTime+delay,s=AC.createBufferSource(),fl=AC.createBiquadFilter(),g=AC.createGain();
  s.buffer=NZB;fl.type=ty;fl.Q.value=q;fl.frequency.setValueAtTime(f0,t);fl.frequency.exponentialRampToValueAtTime(f1,t+d);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+d*.25);g.gain.exponentialRampToValueAtTime(.0001,t+d);
  s.connect(fl);fl.connect(g);g.connect(out);s.start(t,Math.random()*.1);s.stop(t+d+.05)}
const PENTA=[0,2,4,7,9,12,14,16,19,21,24,26,28,31];let chN=0,chT=0;
function chain(){const n=performance.now();if(n-chT>1100)chN=0;chT=n;return Math.min(chN++,PENTA.length-1)}
const sNt=s=>523.25*Math.pow(2,s/12);
const SFX={
  ui(){tone(1250,.045,{v:.05,slide:.7});noise(.03,{v:.025,f0:4000,f1:6000})},
  tap(){tone(760,.07,{type:'triangle',v:.09,slide:1.35,lp:3500});noise(.04,{v:.03,f0:2500,f1:5000})},
  whoosh(){noise(.24,{v:.05,f0:500,f1:2600,q:.8})},
  pick(){tone(620,.09,{type:'triangle',v:.09,slide:1.5,lp:3000});tone(1240,.05,{v:.025,delay:.02})},
  place(){const s=PENTA[chain()];tone(sNt(s),.24,{type:'triangle',v:.1,harm:.3,lp:4200});tone(sNt(s+12),.1,{v:.025,delay:.012})},
  pour(){const s=PENTA[chain()];tone(sNt(s)*.75,.13,{v:.09,slide:1.6});noise(.08,{v:.02,f0:1200,f1:2600})},
  done(c=0){const b=Math.min(c,5);[0,4,7,12].forEach((s,i)=>tone(sNt(s+b),.38,{type:'triangle',v:.075,harm:.3,delay:i*.055,lp:5000}));tone(110,.22,{v:.18,slide:.55});noise(.45,{v:.03,f0:6000,f1:10000,delay:.12,q:.7})},
  err(){tone(210,.16,{v:.13,slide:.62,lp:900});tone(150,.2,{type:'triangle',v:.06,slide:.7,delay:.025,lp:700})},
  undo(){tone(700,.12,{type:'triangle',v:.07,slide:.6,lp:2500})},
  power(){[0,7,12,19].forEach((s,i)=>tone(sNt(s),.16,{type:'triangle',v:.07,delay:i*.04}));noise(.3,{v:.04,f0:800,f1:6000})},
  star(i){const f=[784,988,1319][i]||1319;tone(f,.7,{v:.09,harm:.45});tone(f*1.5,.4,{v:.025,delay:.02});noise(.25,{v:.025,f0:7000,f1:11000,q:.6})},
  coin(){tone(1568,.05,{type:'square',v:.025,lp:5000});tone(2093,.11,{type:'square',v:.025,delay:.045,lp:5000})},
  win(){[0,4,7,12,16].forEach((s,i)=>tone(sNt(s),.3,{type:'triangle',v:.08,harm:.3,delay:i*.085}));[0,4,7,12].forEach(s=>tone(sNt(s),1.3,{v:.035,delay:.45,att:.05}));tone(98,.5,{v:.2,slide:.5,delay:.42});noise(.9,{v:.035,f0:3000,f1:9000,delay:.4,q:.5})},
  lose(){[392,330,262].forEach((f,i)=>tone(f,.32,{type:'triangle',v:.08,delay:i*.16,lp:1800}))}
};
/* hit-stop + screen shake (CSS transform: no redraw cost) */
const JU={sh:0,stop:0,shake(a){if(!save.set||!save.set.rm)this.sh=Math.max(this.sh,a)},hit(t){this.stop=Math.max(this.stop,t)}};
function juTick(dt){if(JU.sh>.25){cv.style.transform=`translate3d(${((Math.random()-.5)*JU.sh).toFixed(1)}px,${((Math.random()-.5)*JU.sh).toFixed(1)}px,0)`;JU.sh*=Math.pow(.002,dt)}else if(JU.sh){JU.sh=0;cv.style.transform=''}}
/* adaptive resolution: drop DPR only if frames stay slow while playing */
let pfN=0,pfS=0,pfBad=0,pfLast=0;
function perfTick(now){if(state!=='play'||document.hidden){pfLast=0;return}if(pfLast){const d=now-pfLast;if(d<120){pfS+=d;pfN++}}pfLast=now;
  if(pfS>=2000&&pfN>20){const avg=pfS/pfN;pfN=0;pfS=0;if(avg>21.5)pfBad++;else pfBad=0;
    if(pfBad>=2&&DPR>1.5){window.DPRCAP=Math.max(1.5,DPR-.5);try{localStorage.setItem('dprcap',window.DPRCAP)}catch(e){}pfBad=0;dispatchEvent(new Event('resize'));track('dpr_drop',{to:window.DPRCAP,avg:Math.round(avg)})}}}
/* UI click + press feel */
document.addEventListener('pointerdown',e=>{if(e.target.closest&&e.target.closest('.btn,.side,.setR,.node,.pill,#hud button')){unlock();SFX.ui()}},true);
/* coin count-up on win */
function countUp(el,to,ms=650){const t0=performance.now();let lastV=-1;(function f(){const k=Math.min(1,(performance.now()-t0)/ms),v=Math.round(to*(1-Math.pow(1-k,3)));el.textContent=v;if(v!==lastV&&v%Math.max(1,Math.round(to/8))===0)SFX.coin();lastV=v;if(k<1)requestAnimationFrame(f)})()}

/* HUD auto-fit: shrink HUD text until every pill fits on one row (narrow phones, large system font) */
(function(){const H_=document.getElementById('hud');if(!H_)return;let busy=0;
 window.fitHud=function(){if(busy||H_.classList.contains('hide'))return;busy=1;const kid=document.body.classList.contains('aud-kid')||document.documentElement.classList.contains('aud-kid');let f=kid?17.5:16;H_.style.setProperty('--hf',f+'px');
  const over=()=>{let w=0,n=0;for(const c of H_.children){if(c.classList.contains('sp')||getComputedStyle(c).display==='none')continue;w+=c.getBoundingClientRect().width;n++}return w+(n)*6+16>H_.clientWidth};
  let k=0;while(over()&&f>10&&k++<40){f-=.5;H_.style.setProperty('--hf',f+'px')}busy=0};
 new MutationObserver(()=>requestAnimationFrame(fitHud)).observe(H_,{subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:['class']});
 addEventListener('resize',()=>setTimeout(fitHud,60));setTimeout(fitHud,500)})();
