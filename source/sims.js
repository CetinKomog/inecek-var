window.__sim={
 I:(lv,T,kid)=>{let wins=0;for(let n=0;n<T;n++){cur=lv;evMode=false;gameGen(lv);state='play';helps=0;let steps=0,act=0;const K=(c,cl)=>c+'_'+cl;
  while(state==='play'&&steps<60000){steps++;act-=1/30;
   if(act<=0){act=kid?.45:.2;const free=bays.indexOf(null);if(free>=0){let lane=-1;const fronts=lanes.map(l=>l[0]);
     if(kid){const o=fronts.map((f,i)=>f?i:-1).filter(i=>i>=0);if(o.length)lane=o[Math.floor(Math.random()*o.length)]}
     else{const cap={};for(const b of bays)if(b){const kk=K(b.col,vcls(b.cap));cap[kk]=(cap[kk]||0)+(b.cap-b.load)}
       const need=[];for(let i=0;i<queue.length&&need.length<3;i++){const q=queue[i],kk=K(q.col,q.cls||0);if(cap[kk]>0){cap[kk]--;continue}if(!need.includes(kk)){need.push(kk);const f=fronts.findIndex(f=>f&&K(f.col,vcls(f.cap))===kk);if(f>=0){cap[kk]=(cap[kk]||0)+fronts[f].cap-1}}}
       for(const kk of need){const f=fronts.findIndex(f=>f&&K(f.col,vcls(f.cap))===kk);if(f>=0){lane=f;break}}
       if(lane<0&&!bays.some(b=>b)){let bi=1e9;fronts.forEach((f,i)=>{if(!f)return;const kk=K(f.col,vcls(f.cap)),qi=queue.findIndex(q=>K(q.col,q.cls||0)===kk);if(qi>=0&&qi<bi){bi=qi;lane=i}})}}
     if(lane>=0)tapLane(lane)}}
   update(1/30)}
  if(state==='win'||state==='winning')wins++}return wins/T},
 C:(lv,T,kid)=>{let wins=0;for(let n=0;n<T;n++){cur=lv;evMode=false;gameGen(lv);state='play';helps=0;let steps=0,act=0;
  while(state==='play'&&steps<90000){steps++;act-=1/30;
   if(act<=0){act=kid?.6:.25;const c0=[];tray.forEach((p,i)=>{if(p&&p.state==='tray')c0.push({p,src:'t',i})});cols.forEach((c,i)=>{if(c.length)c0.push({p:c[0],src:'c',i})});
    if(c0.length&&belt.length<MAXBELT&&!belt.some(b=>b.s<58)&&!movers.length){let pick=null;
     if(kid){if(Math.random()<.7)pick=c0[Math.floor(Math.random()*c0.length)]}
     else{const ex={};for(let s=0;s<4;s++)for(let ix=0;ix<N;ix++){const c=targetFor(s,ix);if(c&&c.st==='full'){const kk=c.col+'_'+(c.big||0);ex[kk]=(ex[kk]||0)+1}}
      const onBelt={};belt.concat(movers).forEach(b=>{const kk=b.col+'_'+(b.big||0);onBelt[kk]=(onBelt[kk]||0)+b.ammo});
      let best=-1e9;for(const c of c0){const kk=c.p.col+'_'+(c.p.big||0),e=(ex[kk]||0)-(onBelt[kk]||0)*.5;if(e>0){const sc=Math.min(e,c.p.ammo)+(c.src==='t'?2:0);if(sc>best){best=sc;pick=c}}}
      if(!pick&&belt.length===0&&tray.filter(x=>!x).length>1)pick=c0.find(c=>c.src==='c')||null}
     if(pick){if(pick.src==='t'){if(launch(pick.p,'t'+pick.i))tray[pick.i]=null}else{if(launch(pick.p,'c'+pick.i))cols[pick.i].shift()}}}}
   update(1/30)}
  if(state==='win'||state==='winning')wins++}return wins/T},
 S:(lv,T,kid)=>{let wins=0,mv=0;for(let n=0;n<T;n++){cur=lv;evMode=false;gameGen(lv);state='play';const seen=new Set();let last=null,steps=0;
  const key=()=>poles.map(p=>p.s.map(i=>i.t).join(',')).join('|');
  while(state==='play'&&steps<400){steps++;const L=[];for(let a=0;a<poles.length;a++)for(let b=0;b<poles.length;b++)if(canMove(a,b)){const A=poles[a],B=poles[b];if(!B.s.length&&topRun(A)===A.s.length)continue;L.push([a,b])}
   if(!L.length)break;let pick=null;
   if(kid){pick=L[Math.floor(Math.random()*L.length)]}
   else{let best=-1e9;for(const[a,b]of L){const A=poles[a],B=poles[b],run=topRun(A),n_=Math.min(run,CAP-B.s.length);let sc=0;
     if(B.s.length&&B.s.length+n_===CAP&&B.s.every(i=>i.t===A.s[A.s.length-1].t))sc+=100;
     if(B.s.length)sc+=10+n_*2;else sc+=(A.s.length>run?4:-20);
     if(n_<run)sc-=6;if(A.s.length-n_>0&&A.s[A.s.length-n_-1].t===A.s[A.s.length-1].t)sc-=3;
     if(last&&last[0]===b&&last[1]===a)sc-=50;
     const sv=A.s.splice(A.s.length-n_,n_);B.s.push(...sv);const kk=key();B.s.splice(B.s.length-n_,n_);A.s.push(...sv);if(seen.has(kk))sc-=80;sc+=Math.random()*2;
     if(sc>best){best=sc;pick=[a,b]}}}
   last=pick;doMove(pick[0],pick[1]);seen.add(key());if(poles.every(p=>p.done||!p.s.length)){state='winning'}}
  if(state==='winning'){wins++;mv+=moves}}return [wins/T,wins?mv/wins:0]}
};
window.__sim.SV=(lv,T)=>{let ok=0,tot=0,depthSum=0;for(let n=0;n<T;n++){cur=lv;gameGen(lv);
  const P=poles.map(p=>({s:p.s.map(i=>i.t),th:!!p.thick,si:!!p.sis}));const big=BIGK,mini=MINIK;
  const fit=(t,p)=>big.has(t)?p.th:mini.has(t)?p.si:!p.si;
  const key=()=>P.map(p=>(p.th?'T':p.si?'S':'N')+p.s.join('')).sort().join('|');
  const done=()=>P.every(p=>!p.s.length||(p.s.length===CAP&&p.s.every(t=>t===p.s[0])));
  const seen=new Set();let nodes=0,found=false,best=1e9;
  const dfs=(d)=>{if(found||nodes>40000)return;nodes++;if(done()){found=true;best=d;return}const k_=key();if(seen.has(k_))return;seen.add(k_);
    for(let a=0;a<P.length;a++){const A=P[a];if(!A.s.length)continue;if(A.s.length===CAP&&A.s.every(t=>t===A.s[0]))continue;const t=A.s[A.s.length-1];let run=0;for(let j=A.s.length-1;j>=0&&A.s[j]===t;j--)run++;
      for(let b=0;b<P.length;b++){if(a===b)continue;const B=P[b];if(B.s.length>=CAP||!fit(t,B))continue;if(B.s.length&&B.s[B.s.length-1]!==t)continue;if(!B.s.length&&run===A.s.length)continue;
        const n_=Math.min(run,CAP-B.s.length);const mv=A.s.splice(A.s.length-n_,n_);B.s.push(...mv);dfs(d+1);B.s.splice(B.s.length-n_,n_);A.s.push(...mv);if(found)return}}};
  dfs(0);tot++;if(found){ok++;depthSum+=best}}return [ok/tot,ok?depthSum/ok:0]};
window.__sim.bake=()=>{SC={};const t0=performance.now();const r=[];for(let i=0;i<7;i++){const a=performance.now();ringBake(i);r.push(Math.round(performance.now()-a))}return [Math.round(performance.now()-t0),r,S*DPR]};
window.__sim.gt=(lv,T)=>{const t0=performance.now();let e=0;for(let i=0;i<T;i++){gameGen(lv);e+=poles.filter(p=>!p.s.length).length}return [Math.round((performance.now()-t0)/T),e/T,poles.length]};
window.__sim.gallery=()=>{const c=document.createElement('canvas');c.width=7*80;c.height=2*80;const g=c.getContext('2d');g.fillStyle='#8a5a32';g.fillRect(0,0,c.width,c.height);for(let i=0;i<=MYS;i++){const r=ringBake(i),x=(i%7)*80,y=Math.floor(i/7)*80;g.drawImage(r.back,x+8,y+10,64,50);g.drawImage(r.front,x+8,y+10,64,50);g.fillStyle='#fff';g.font='10px sans-serif';g.fillText(KIND[i].tr,x+6,y+76)}return c.toDataURL()};
