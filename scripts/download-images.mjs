// One-time migration helper: downloads every photo used by the site from the old
// Google Site, shrinks it, and writes  public/img/<id>.webp  (+ a small thumbnail).
//
//   npm install
//   npm run images
//
// Safe to re-run: files that already exist are skipped. Commit public/img afterwards,
// then the old Google Site is no longer needed for the pictures.
import { readFileSync, existsSync, mkdirSync, writeFileSync } from 'node:fs';
import sharp from 'sharp';

const manifest = JSON.parse(readFileSync(process.env.IMG_MANIFEST ?? 'scripts/image-manifest.json', 'utf8'));
const OUT = process.env.IMG_OUT ?? 'public/img';
mkdirSync(`${OUT}/t`, { recursive: true });

const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36';
const variants = (u) => [...new Set([u, u.replace('/u/0/', '/'), u.replace(/=w\d+.*$/, '=w1600')])];

async function getBuffer(url) {
  for (const v of variants(url)) {
    try {
      const r = await fetch(v, { headers: { 'user-agent': UA }, redirect: 'follow' });
      if (r.ok && (r.headers.get('content-type') || '').startsWith('image/')) return Buffer.from(await r.arrayBuffer());
    } catch { /* try next variant */ }
  }
  return null;
}

const entries = Object.entries(manifest);
const failed = [];
let done = 0, skipped = 0, next = 0;

async function worker() {
  while (next < entries.length) {
    const [id, url] = entries[next++];
    const full = `${OUT}/${id}.webp`, thumb = `${OUT}/t/${id}.webp`;
    if (existsSync(full) && existsSync(thumb)) { skipped++; continue; }
    let buf = null;
    for (let attempt = 0; attempt < 3 && !buf; attempt++) buf = await getBuffer(url);
    if (!buf) { failed.push(`${id} ${url}`); continue; }
    const img = sharp(buf).rotate();
    await img.clone().resize({ width: 1600, withoutEnlargement: true }).webp({ quality: 78 }).toFile(full);
    await img.clone().resize({ width: 480, withoutEnlargement: true }).webp({ quality: 70 }).toFile(thumb);
    if (++done % 25 === 0) console.log(`  ${done + skipped}/${entries.length}`);
  }
}
await Promise.all(Array.from({ length: 6 }, worker));

console.log(`Downloaded ${done}, already had ${skipped}, failed ${failed.length}, total ${entries.length}.`);
if (failed.length) {
  writeFileSync('scripts/image-failures.txt', failed.join('\n') + '\n');
  console.log('Failures listed in scripts/image-failures.txt (save those pictures by hand into public/img/<id>.webp).');
}
