# Android wrapper (Capacitor)

Wraps the game's `../index.html` as an Android app. Nothing here changes the game itself.

| File | Purpose |
|---|---|
| `admob.config.json` | **All AdMob IDs** (now Google's test IDs) + `isTesting`, `kidsApp`, `useConsent` |
| `native-bridge.js` | Defines `window.AdBridge` / `window.IAPBridge`, back button, fullscreen. Injected before the game script |
| `scripts/prepare-www.mjs` | Copies `../index.html` to `www/` and injects the bridge |
| `scripts/patch-android.mjs` | Idempotent Android patches: portrait, AdMob app ID, signing, dark splash, immersive `MainActivity` |
| `scripts/make-icons.mjs` | Icon + splash sources from `../store/icon512.png` (`npm run icons`) |

## Build

```bash
npm ci
npm run build      # www → cap sync → patches → gradlew bundleRelease
# result: android/app/build/outputs/bundle/release/app-release.aab
```

Release signing reads `C:/komog/keys/keystore.properties` (outside the repo; override with the
`KOMOG_KEYSTORE_PROPS` env var). Keys:
`storeFile`, `storePassword`, `keyAlias`, `keyPassword`.

## Going live with real ads

1. Put the real IDs in `admob.config.json` and set `"isTesting": false`.
2. Bump `versionCode` / `versionName` in `android/app/build.gradle`.
3. `npm run build`.

In-app purchases are not implemented: `IAPBridge.buy` always fails, so "Remove ads" cannot be granted for free.
