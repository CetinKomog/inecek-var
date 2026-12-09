/* ===== ads & IAP layer: AdMob-ready bridge (window.AdBridge / window.IAPBridge from the native wrapper), web mock fallback ===== */
save.ads=Object.assign({noAds:false,lastInter:0,winsSince:0,rwDay:'',rwN:0,shopFree:0},save.ads||{});
const ADCFG=Object.assign({inter:!AUD.kid,interFrom:10,interEvery:3,interGapS:120,rwMax:15,price:'₺49,99'},G.adcfg||{});
let sessionStart=Date.now();
const AT2={tr:{ad:'Reklam',adSkip:s=>'Ödül '+s+' sn sonra',adTest:'Test reklamı (yayında gerçek reklam çıkar)',x2:'Reklam izle: 2 kat coin',x2ok:'Coin ikiye katlandı!',noAds:'Reklamları kaldır',noAdsX:'Ara reklamlar tamamen kalkar. Ödüllü reklamlar isteğe bağlı kalır.',bought:'Reklamlar kaldırıldı. Teşekkürler!',free:'Bedava 50 coin (reklam)',freeWait:m=>m+' dk sonra',fail:'Reklam şu an yok, sonra dene',limit:'Bugünlük reklam hakkı doldu',restore:'Satın alımları geri yükle'},
 en:{ad:'Ad',adSkip:s=>'Reward in '+s+'s',adTest:'Test ad (real ads in the store build)',x2:'Watch ad: double coins',x2ok:'Coins doubled!',noAds:'Remove ads',noAdsX:'Interstitial ads disappear for good. Rewarded ads stay optional.',bought:'Ads removed. Thank you!',free:'Free 50 coins (ad)',freeWait:m=>'in '+m+' min',fail:'No ad right now, try later',limit:'Daily ad limit reached',restore:'Restore purchases'}};
const at2=()=>AT2[save.lang];
document.body.insertAdjacentHTML('beforeend',`<div id="adMock" class="hide"><div class="adBox"><b id="adT"></b><div class="adBar"><i id="adFill"></i></div><small id="adS"></small><button id="adClose" class="hide">✕</button></div></div>`);
function mockAd(sec,cb){show('adMock',true);$('adT').textContent=at2().adTest;$('adClose').classList.add('hide');const t0=performance.now();
  try{if(typeof MG!=='undefined'&&MG)MG.gain.value=0}catch(e){}
  const iv=setInterval(()=>{const k=Math.min(1,(performance.now()-t0)/(sec*1000));$('adFill').style.width=k*100+'%';$('adS').textContent=k<1?at2().adSkip(Math.ceil(sec*(1-k))):'';
    if(k>=1){clearInterval(iv);$('adClose').classList.remove('hide');$('adClose').onclick=()=>{show('adMock',false);try{musVol()}catch(e){}cb(true)}}},100)}
const Ads={
  rwLeft(){const d=dkey(Date.now());if(save.ads.rwDay!==d){save.ads.rwDay=d;save.ads.rwN=0}return ADCFG.rwMax-save.ads.rwN},
  rewarded(pl,onReward){if(this.rwLeft()<=0){toast(at2().limit);return}track('ad_rw_req',{pl,lvl:cur});
    const done=ok=>{if(ok){save.ads.rwN++;store();track('ad_rw_ok',{pl});onReward()}else{toast(at2().fail);track('ad_rw_fail',{pl})}};
    if(window.AdBridge&&AdBridge.rewarded)AdBridge.rewarded(pl,done);else mockAd(3,done)},
  afterWin(next){const a=save.ads;a.winsSince++;store();
    const ok=ADCFG.inter&&!a.noAds&&!dailyMode&&cur>=ADCFG.interFrom&&a.winsSince>=ADCFG.interEvery&&(Date.now()-a.lastInter)/1000>=ADCFG.interGapS&&(Date.now()-sessionStart)>180000;
    if(!ok){next();return}a.winsSince=0;a.lastInter=Date.now();store();track('ad_inter',{lvl:cur});
    if(window.AdBridge&&AdBridge.interstitial)AdBridge.interstitial(()=>next());else mockAd(2,()=>next())},
  buyNoAds(){track('iap_req',{sku:'no_ads'});const fin=ok=>{if(ok){save.ads.noAds=true;store();toast(at2().bought);track('iap_ok',{sku:'no_ads'});try{SFX.power()}catch(e){}}};
    if(window.IAPBridge&&IAPBridge.buy)IAPBridge.buy('no_ads',fin);else popup(at2().noAds,at2().noAdsX,'<small style="opacity:.6">'+at2().adTest+'</small>',ADCFG.price,()=>fin(true))},
  restore(){if(window.IAPBridge&&IAPBridge.restore)IAPBridge.restore(list=>{if(list&&list.includes('no_ads')){save.ads.noAds=true;store();toast(at2().bought)}})}
};
/* continue-after-lose: route through rewarded */
{const b=$('bAd'),h=b.onclick;if(h)b.onclick=e=>{unlock();Ads.rewarded('continue',()=>h(e))}}
/* win: double coins + interstitial between levels */
$('bMap').insertAdjacentHTML('beforebegin','<button class="btn ghost hide" id="bX2"></button>');
let x2Amt=0;
const _wl2=winLevel;winLevel=function(st){_wl2(st);x2Amt=Math.max(0,earned||0);const b=$('bX2');b.textContent='▶ '+at2().x2;b.classList.toggle('hide',!(x2Amt>0&&Ads.rwLeft()>0))};
$('bX2').onclick=()=>{unlock();Ads.rewarded('x2',()=>{save.coins+=x2Amt;earned+=x2Amt;store();$('bX2').classList.add('hide');countUp($('wCoins'),x2Amt*2,700);toast(at2().x2ok);hud();try{mapHud()}catch(e){}})};
{const b=$('bNext'),h=b.onclick;b.onclick=e=>{$('bX2').classList.add('hide');Ads.afterWin(()=>h(e))}}
{const b=$('bMap'),h=b.onclick;b.onclick=e=>{$('bX2').classList.add('hide');if(state==='win')Ads.afterWin(()=>h(e));else h(e)}}

/* settings rows: remove ads / restore / playtest export */
const _os=openSettings;openSettings=function(){_os();const u=at2(),r=$('popReward');
  const row=(id,l,v)=>`<button class="setR" id="${id}"><span>${l}</span><b>${v}</b></button>`;
  r.insertAdjacentHTML('beforeend',(save.ads.noAds?'':row('sNoAds',u.noAds,ADCFG.price))+row('sRestore',u.restore,'↻')+row('sLog',save.lang==='tr'?'Test kaydını kopyala':'Copy playtest log','⧉'));
  if($('sNoAds'))$('sNoAds').onclick=()=>{show('pop',false);Ads.buyNoAds()};$('sRestore').onclick=()=>Ads.restore();$('sLog').onclick=exportLog};

/* ===== playtest log ===== */
let lvT0=0,demoT0=0,demoKey=null;
const secs=()=>Math.round((performance.now()-lvT0)/100)/10;
const _go3=go;go=function(){_go3();lvT0=performance.now();track('lv_d',{lvl:cur,d:Dh(cur),ease:EASE,mode:dailyMode?'daily':evMode?'event':'map'})};
const _wl3=winLevel;winLevel=function(st){track('lv_time',{lvl:cur,sec:secs(),res:'win'});_wl3(st)};
const _ol3=onLose;onLose=function(l){track('lv_time',{lvl:cur,sec:secs(),res:'lose'});_ol3(l)};
const _sd=showDemo;showDemo=function(k){_sd(k);if(G.demos&&G.demos[k]){demoT0=performance.now();demoKey=k}};
$('popBtn').addEventListener('pointerdown',()=>{if(demoKey!==null){track('demo_read',{key:demoKey,sec:Math.round((performance.now()-demoT0)/100)/10});demoKey=null}},true);
document.addEventListener('visibilitychange',()=>{if(document.hidden&&state==='play')track('quit_mid',{lvl:cur,sec:secs()})});
track('session',{w:innerWidth,h:innerHeight,dpr:window.devicePixelRatio||1,ua:navigator.userAgent.slice(0,80)});
function logSummary(){const L=save.log,lv={};let demo=[],hints=0,quits=0,ses=0;
  for(const e of L){if(e.ev==='lv_time'){const o=lv[e.lvl]||(lv[e.lvl]={a:0,w:0,t:0});o.a++;o.t+=e.sec;if(e.res==='win')o.w++}
    else if(e.ev==='demo_read')demo.push(e.key+':'+e.sec+'s');else if(e.ev==='hint_idle')hints++;else if(e.ev==='quit_mid')quits++;else if(e.ev==='session')ses++}
  const rows=Object.keys(lv).sort((a,b)=>a-b).map(k=>{const o=lv[k];return `B${+k+1}: ${o.w}/${o.a} kazandı, ort ${Math.round(o.t/o.a)} sn`});
  return `${document.title} test kaydı\nOturum: ${ses} · İpucu eli: ${hints} · Bölüm ortasında çıkış: ${quits}\nÖğretici okuma: ${demo.join(', ')||'-'}\n${rows.join('\n')}`}
function exportLog(){const t=logSummary()+'\n\nRAW:'+JSON.stringify(save.log.slice(-1500));track('log_export',{});
  const done=()=>toast(save.lang==='tr'?'Test kaydı kopyalandı':'Playtest log copied');
  if(navigator.clipboard)navigator.clipboard.writeText(t).then(done,()=>{popup('Log','','<textarea style="width:100%;height:200px">'+t.replace(/</g,'&lt;')+'</textarea>',ut().ok,()=>{})});else done()}
