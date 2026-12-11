/* ===== Native bridge (Capacitor + AdMob) =====
   Injected by scripts/prepare-www.mjs into www/index.html, before the game script.
   Every ad ID lives in app/admob.config.json (the block below is filled from it at build time). */
(function () {
  'use strict';
  var CFG = /*__ADMOB_CONFIG__*/{};

  var Cap = window.Capacitor;
  var native = !!(Cap && Cap.isNativePlatform && Cap.isNativePlatform());
  var P = (Cap && Cap.Plugins) || {};
  var AdMob = P.AdMob, App = P.App, StatusBar = P.StatusBar;

  /* In-app purchases are not ready yet: never grant "Remove ads" for free. */
  window.IAPBridge = {
    buy: function (sku, fin) { try { fin(false); } catch (e) {} },
    restore: function (cb) { /* no-op until billing is implemented */ }
  };

  if (!native || !AdMob) return; // plain browser: the game keeps its own test-ad fallback

  var $ = function (id) { return document.getElementById(id); };
  var log = function () { try { console.log.apply(console, ['[AdBridge]'].concat([].slice.call(arguments))); } catch (e) {} };

  /* ---------- game audio mute while an ad is on screen ---------- */
  var audioWasRunning = false;
  function muteGame() {
    try {
      if (typeof AC !== 'undefined' && AC && AC.state === 'running') { audioWasRunning = true; AC.suspend(); }
      else audioWasRunning = false;
    } catch (e) {}
  }
  function unmuteGame() {
    try { if (audioWasRunning && typeof AC !== 'undefined' && AC) AC.resume(); } catch (e) {}
    audioWasRunning = false;
  }

  /* ---------- AdMob state ---------- */
  var allowed = false;       // consent obtained and SDK initialised
  var readyP = null;         // init promise
  var rw = { ready: false, loading: false, retry: 0 };
  var it = { ready: false, loading: false, retry: 0 };
  var current = null;        // handlers of the ad currently on screen
  var adShowing = false;

  function adOpts(id) {
    var o = { adId: id, isTesting: !!CFG.isTesting, immersiveMode: true };
    if (CFG.kidsApp) o.npa = true; // never personalised ads in the kids app
    return o;
  }

  function backoff(s) { return Math.min(60000, 4000 * Math.pow(2, s.retry++)); }

  function loadRewarded() {
    if (!allowed || rw.ready || rw.loading) return;
    rw.loading = true;
    AdMob.prepareRewardVideoAd(adOpts(CFG.rewardedId)).then(function () {
      rw.ready = true; rw.retry = 0;
    }).catch(function (e) {
      log('rewarded load failed', e && e.message);
      setTimeout(loadRewarded, backoff(rw));
    }).then(function () { rw.loading = false; });
  }

  function loadInterstitial() {
    if (!allowed || it.ready || it.loading) return;
    it.loading = true;
    AdMob.prepareInterstitial(adOpts(CFG.interstitialId)).then(function () {
      it.ready = true; it.retry = 0;
    }).catch(function (e) {
      log('interstitial load failed', e && e.message);
      setTimeout(loadInterstitial, backoff(it));
    }).then(function () { it.loading = false; });
  }

  function init() {
    if (readyP) return readyP;
    readyP = (async function () {
      try {
        if (CFG.useConsent) {
          var info = await AdMob.requestConsentInfo();
          if (info.isConsentFormAvailable && info.status === 'REQUIRED') {
            info = await AdMob.showConsentForm();
          }
          if (info.canRequestAds === false) { log('consent: ads not allowed'); return false; }
        }
        var initOpts = {};
        if (CFG.kidsApp) {
          initOpts.tagForChildDirectedTreatment = true;
          initOpts.tagForUnderAgeOfConsent = true;
          initOpts.maxAdContentRating = 'General'; // = G
        }
        await AdMob.initialize(initOpts);
        allowed = true;
        loadRewarded();
        loadInterstitial();
        return true;
      } catch (e) {
        log('init failed', e && e.message);
        readyP = null; // allow a later retry
        return false;
      }
    })();
    return readyP;
  }

  /* persistent listeners, dispatched to whatever ad is on screen */
  function on(ev, fn) { try { AdMob.addListener(ev, fn); } catch (e) {} }
  on('onRewardedVideoAdDismissed', function () { if (current && current.kind === 'rw') current.dismissed(); });
  on('onRewardedVideoAdFailedToShow', function () { if (current && current.kind === 'rw') current.fail(); });
  on('interstitialAdDismissed', function () { if (current && current.kind === 'it') current.dismissed(); });
  on('interstitialAdFailedToShow', function () { if (current && current.kind === 'it') current.fail(); });

  function waitFor(cond, ms) {
    return new Promise(function (res) {
      var t0 = Date.now();
      (function tick() {
        if (cond()) return res(true);
        if (Date.now() - t0 > ms) return res(false);
        setTimeout(tick, 250);
      })();
    });
  }

  /* ---------- the globals the game calls ---------- */
  window.AdBridge = {
    rewarded: function (placement, done) {
      var called = false;
      var cb = function (ok) { if (called) return; called = true; setTimeout(function () { try { done(!!ok); } catch (e) {} }, 0); };
      if (adShowing) return cb(false);
      init().then(function (ok) {
        if (!ok) return false;
        loadRewarded();
        return waitFor(function () { return rw.ready; }, 6000);
      }).then(function (ready) {
        if (!ready) return cb(false);
        var earned = false, finished = false;
        var finish = function (ok) {
          if (finished) return; finished = true;
          current = null; adShowing = false; rw.ready = false;
          unmuteGame(); loadRewarded(); cb(ok);
        };
        current = { kind: 'rw', dismissed: function () { finish(earned); }, fail: function () { finish(false); } };
        adShowing = true; muteGame();
        AdMob.showRewardVideoAd().then(function () {
          earned = true; // reward is reported before the ad closes; we hand it over on Dismissed
        }).catch(function (e) {
          log('rewarded show', placement, e && (e.code || e.message));
          finish(false);
        });
      });
    },

    interstitial: function (next) {
      var called = false;
      var go = function () { if (called) return; called = true; setTimeout(function () { try { next(); } catch (e) {} }, 0); };
      if (adShowing || !allowed || !it.ready) { loadInterstitial(); return go(); }
      var finished = false;
      var finish = function () {
        if (finished) return; finished = true;
        current = null; adShowing = false; it.ready = false;
        unmuteGame(); loadInterstitial(); go();
      };
      current = { kind: 'it', dismissed: finish, fail: finish };
      adShowing = true; muteGame();
      AdMob.showInterstitial().catch(function (e) { log('interstitial show', e && (e.code || e.message)); finish(); });
    }
  };

  /* ---------- Android back button ---------- */
  function shown(id) { var e = $(id); return !!(e && !e.classList.contains('hide')); }
  function onBack() {
    if (adShowing || shown('adMock')) return;
    if (shown('pop')) {
      var b = $('popBtn'), t = (b && b.textContent || '').trim(), starts = [];
      try { starts.push(ut().start); } catch (e) {}
      try { starts.push(at().dPlay); } catch (e) {}
      if (t && starts.indexOf(t) >= 0) {
        // "Start level" / "Play daily" popup: back cancels instead of starting
        $('pop').classList.add('hide');
        try { if (typeof state !== 'undefined' && state !== 'play' && typeof openMap === 'function') openMap(); } catch (e) {}
      } else if (b) {
        b.click(); // OK / Close / Claim / Later
      } else {
        $('pop').classList.add('hide');
      }
      return;
    }
    if (shown('shop') && $('shopClose')) { $('shopClose').click(); return; }
    if (shown('ev') && $('evClose')) { $('evClose').click(); return; }
    if (App && App.minimizeApp) App.minimizeApp();
  }
  if (App && App.addListener) App.addListener('backButton', onBack);

  /* ---------- immersive: keep status bar hidden (navigation bar is handled natively) ---------- */
  function hideBars() { try { StatusBar && StatusBar.hide && StatusBar.hide(); } catch (e) {} }
  hideBars();
  if (App && App.addListener) App.addListener('resume', hideBars);

  /* start consent + SDK once the page has loaded */
  if (document.readyState === 'complete') setTimeout(init, 500);
  else window.addEventListener('load', function () { setTimeout(init, 500); });
})();
