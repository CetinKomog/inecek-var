# Source

Shared engine and build pipeline for **İnecek Var!**, **Çay Ocağı** and **Simitçi**.
The same `source/` folder lives in all three repos; one build produces all three games.

| File | What it is |
|---|---|
| `base/*.html` | Core game of each title (rules, rendering, input) |
| `build.py` | Build script: patches each base game, injects shared systems, writes `dist/<game>/index.html` (+ a test build with bots) |
| `extras.py` | Game-specific additions (shops, sprites, Simitçi 3D ring renderer, level generator + solver) |
| `audg.py` | Per-game audience config, tutorial demos, level seeds, sound hooks, extra CSS |
| `prog.js` | Meta systems: map, cities, chests, streaks, events, shop, rank, difficulty curve |
| `aud.js` | Audience layer: settings, colour-blind mode, hints, adaptive difficulty, daily level, parental gate, album, visual tutorials |
| `juice.js` | Synthesized SFX, hit-stop, screen shake, adaptive resolution |
| `ads.js` | Rewarded / interstitial ads + remove-ads purchase (native bridge or web mock), playtest log |
| `frgen.py`, `fr_map.py` | French locale: translation table and runtime installer |
| `music.js` | Generative per-city music, skylines, weather |
| `sims.js` | Test bots and solver used to validate levels (test build only) |
| `shared.css`, `shared.html` | Shared UI |

## Build

```bash
cd source
python3 build.py
# outputs: ../dist/<game>/index.html  → copy your game's file to the repo root as index.html
```

Requires Python 3 only.
