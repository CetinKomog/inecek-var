// Copies the game's ../index.html into www/ and injects the native bridge
// (with the IDs from admob.config.json) right before the game script.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const app = join(dirname(fileURLToPath(import.meta.url)), '..');
const src = readFileSync(join(app, '..', 'index.html'), 'utf8');
const cfg = JSON.parse(readFileSync(join(app, 'admob.config.json'), 'utf8'));
delete cfg._readme;
const bridge = readFileSync(join(app, 'native-bridge.js'), 'utf8')
  .replace('/*__ADMOB_CONFIG__*/{}', JSON.stringify(cfg, null, 2));

const marker = '<script>';
const at = src.indexOf(marker);
if (at < 0) throw new Error('No <script> tag found in ../index.html');
if (src.includes('window.AdBridge = {')) throw new Error('Bridge already present in source');

const out = src.slice(0, at) + '<script>\n' + bridge + '\n</script>\n' + src.slice(at);
mkdirSync(join(app, 'www'), { recursive: true });
writeFileSync(join(app, 'www', 'index.html'), out);
console.log(`www/index.html written (${out.length} bytes, bridge injected, kidsApp=${!!cfg.kidsApp}, consent=${!!cfg.useConsent})`);
