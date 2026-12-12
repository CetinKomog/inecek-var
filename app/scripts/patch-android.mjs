// Idempotent patches on the generated android/ project (run after `npx cap add android`).
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const app = join(dirname(fileURLToPath(import.meta.url)), '..');
const cap = JSON.parse(readFileSync(join(app, 'capacitor.config.json'), 'utf8'));
const ads = JSON.parse(readFileSync(join(app, 'admob.config.json'), 'utf8'));
const A = join(app, 'android', 'app');
const main = join(A, 'src', 'main');
const edit = (p, fn) => { const s = readFileSync(p, 'utf8'); const o = fn(s); if (o !== s) { writeFileSync(p, o); console.log('patched', p.replace(app, '.')); } };
const must = (s, re, what) => { if (!re.test(s)) throw new Error('pattern not found: ' + what); return s; };

/* ---- AndroidManifest.xml ---- */
edit(join(main, 'AndroidManifest.xml'), s => {
  if (!s.includes('xmlns:tools=')) s = s.replace('<manifest xmlns:android="http://schemas.android.com/apk/res/android"', '<manifest xmlns:android="http://schemas.android.com/apk/res/android"\n    xmlns:tools="http://schemas.android.com/tools"');
  if (!s.includes('android:screenOrientation')) s = must(s, /android:name="\.MainActivity"/, 'MainActivity').replace('android:name=".MainActivity"', 'android:name=".MainActivity"\n            android:screenOrientation="portrait"');
  if (!s.includes('com.google.android.gms.ads.APPLICATION_ID')) s = s.replace(/(\s*)<\/application>/, '$1    <meta-data\n            android:name="com.google.android.gms.ads.APPLICATION_ID"\n            android:value="@string/admob_app_id" />$1</application>');
  const rm = p => '<uses-permission android:name="' + p + '" tools:node="remove" />';
  const kidsRemove = [rm('com.google.android.gms.permission.AD_ID'),
    ...['ACCESS_ADSERVICES_AD_ID', 'ACCESS_ADSERVICES_TOPICS', 'ACCESS_ADSERVICES_ATTRIBUTION'].map(p => rm('android.permission.' + p))];
  if (ads.kidsApp && !s.includes(kidsRemove[0])) s = s.replace('<uses-permission android:name="android.permission.INTERNET" />', '<uses-permission android:name="android.permission.INTERNET" />\n    <!-- Kids app (Google Play Families): no advertising ID, no Privacy Sandbox ad APIs -->\n    ' + kidsRemove.join('\n    '));
  return s;
});

/* ---- app/build.gradle: version, AdMob app id from admob.config.json, release signing ---- */
edit(join(A, 'build.gradle'), s => {
  // versionCode / versionName are bumped by hand in build.gradle; do not reset them here.
  // R8 must stay OFF for release: Capacitor uses reflection (plugins, Bridge) and obfuscation crashes the app at launch.
  s = s.replace(/minifyEnabled true/g, 'minifyEnabled false');
  if (!s.includes('shrinkResources')) s = s.replace(/(\n(\s*)minifyEnabled false)/, '$1\n$2shrinkResources false');
  if (!s.includes('admob_app_id')) s = must(s, /testInstrumentationRunner .*\n/, 'defaultConfig').replace(/(testInstrumentationRunner .*\n)/, '$1        // AdMob application ID comes from app/admob.config.json (single place for all ad IDs)\n        resValue "string", "admob_app_id", new groovy.json.JsonSlurper().parse(rootProject.file("../admob.config.json")).appId\n');
  if (!s.includes('signingConfigs')) {
    s = s.replace(/(\n\s*buildTypes \{)/, `
    // Upload key lives OUTSIDE the repo. Override the location with the KOMOG_KEYSTORE_PROPS env var.
    def keystorePropsFile = file(System.getenv("KOMOG_KEYSTORE_PROPS") ?: "C:/komog/keys/keystore.properties")
    signingConfigs {
        release {
            if (keystorePropsFile.exists()) {
                def kp = new Properties()
                keystorePropsFile.withReader("UTF-8") { kp.load(it) }
                storeFile file(kp['storeFile'])
                storePassword kp['storePassword']
                keyAlias kp['keyAlias']
                keyPassword kp['keyPassword']
            }
        }
    }$1`);
    s = s.replace(/(release \{\n\s*minifyEnabled)/, 'release {\n            if (keystorePropsFile.exists()) signingConfig signingConfigs.release\n            minifyEnabled');
  }
  if (!s.includes('buildFeatures')) s = s.replace(/(\n\s*buildTypes \{)/, '\n    buildFeatures { resValues = true }$1');
  return s;
});

/* ---- dark window / splash background ---- */
writeFileSync(join(main, 'res', 'values', 'komog_colors.xml'),
  `<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="game_bg">${cap.backgroundColor}</color>\n</resources>\n`);
edit(join(main, 'res', 'values', 'styles.xml'), s => {
  if (!s.includes('@color/game_bg')) {
    s = s.replace('<item name="android:background">@null</item>', '<item name="android:background">@null</item>\n        <item name="android:windowBackground">@color/game_bg</item>\n        <item name="android:navigationBarColor">@color/game_bg</item>');
    s = s.replace('<item name="android:background">@drawable/splash</item>', '<item name="android:background">@drawable/splash</item>\n        <item name="windowSplashScreenBackground">@color/game_bg</item>\n        <item name="postSplashScreenTheme">@style/AppTheme.NoActionBar</item>');
  }
  return s;
});

/* ---- MainActivity (immersive) ---- */
const pkgPath = join(main, 'java', ...cap.appId.split('.'), 'MainActivity.java');
const tpl = readFileSync(join(app, 'scripts', 'MainActivity.java.tpl'), 'utf8').replace('__PACKAGE__', cap.appId);
if (!existsSync(pkgPath) || readFileSync(pkgPath, 'utf8') !== tpl) { writeFileSync(pkgPath, tpl); console.log('wrote MainActivity.java'); }
console.log('android patch done');
