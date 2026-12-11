// Builds the source images for @capacitor/assets from ../store/icon512.png.
// @capacitor/assets insets both adaptive layers by 16.7%, so each layer maps to the
// 72dp visible viewport: the full-bleed art fits it and only the mask's corners trim it.
import sharp from 'sharp';
import { readFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const app = join(dirname(fileURLToPath(import.meta.url)), '..');
const icon = join(app, '..', 'store', 'icon512.png');
const out = join(app, 'assets');
mkdirSync(out, { recursive: true });
const bg = JSON.parse(readFileSync(join(app, 'capacitor.config.json'), 'utf8')).backgroundColor;

const S = 1024;

// --mipmaps (run after capacitor-assets): rewrite the adaptive layers at full 108dp resolution,
// because capacitor-assets writes them at 48dp and the launcher would upscale them.
if (process.argv.includes('--mipmaps')) {
  const res = join(app, 'android', 'app', 'src', 'main', 'res');
  for (const [d, px] of Object.entries({ mdpi: 108, hdpi: 162, xhdpi: 216, xxhdpi: 324, xxxhdpi: 432 })) {
    for (const n of ['ic_launcher_foreground.png', 'ic_launcher_background.png'])
      await sharp(icon).resize(px, px, { kernel: 'lanczos3' }).png().toFile(join(res, 'mipmap-' + d, n));
  }
  console.log('adaptive icon layers rewritten at 108dp');
  process.exit(0);
}
const full = await sharp(icon).resize(S, S, { kernel: 'lanczos3' }).png().toBuffer();
for (const name of ['icon-only.png', 'icon-foreground.png', 'icon-background.png']) await sharp(full).toFile(join(out, name));

// splash: game background colour with the icon in the middle (rounded corners)
const R = 600, mask = Buffer.from(`<svg width="${R}" height="${R}"><rect width="${R}" height="${R}" rx="120" ry="120"/></svg>`);
const rounded = await sharp(icon).resize(R, R, { kernel: 'lanczos3' }).composite([{ input: mask, blend: 'dest-in' }]).png().toBuffer();
for (const name of ['splash.png', 'splash-dark.png']) {
  await sharp({ create: { width: 2732, height: 2732, channels: 4, background: bg } })
    .composite([{ input: rounded, gravity: 'center' }]).png().toFile(join(out, name));
}
console.log('assets/ written from store/icon512.png, splash bg', bg);
