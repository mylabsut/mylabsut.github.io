// Downloads the site's photos by visiting the LIVE Google Site in a headless browser.
// (The picture links saved in the original export have expired, so they cannot be used.)
//
//   npm install --no-save playwright
//   npx playwright install --with-deps chromium
//   node scripts/fetch-images-browser.mjs
//
// Safe to re-run: photos that already exist in public/img are skipped.
import { chromium } from 'playwright';
import sharp from 'sharp';
import { readFileSync, existsSync, mkdirSync, writeFileSync } from 'node:fs';

const BASE = 'https://sites.google.com/view/mylabatsut/';
const OUT = 'public/img';
const expected = JSON.parse(readFileSync('scripts/page-images.json', 'utf8')); // page title -> photo ids in order
mkdirSync(`${OUT}/t`, { recursive: true });
const ICONS = new Set(['Email', 'Facebook', 'Link', 'LinkedIn', 'Phone number']);
const have = (id) => existsSync(`${OUT}/${id}.webp`) && existsSync(`${OUT}/t/${id}.webp`);

const browser = await chromium.launch();
const ctx = await browser.newContext({
  userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36',
  viewport: { width: 1400, height: 900 },
});
const page = await ctx.newPage();

const queue = [BASE + 'home'];
const seen = new Set();
const problems = [];
let saved = 0, skipped = 0;

async function save(id, url) {
  if (have(id)) { skipped++; return true; }
  for (let attempt = 0; attempt < 5; attempt++) {
    await new Promise((r) => setTimeout(r, attempt ? 3000 * attempt : 250));
    try {
      const r = await ctx.request.get(url, { headers: { referer: 'https://sites.google.com/' } });
      if (r.ok() && (r.headers()['content-type'] || '').startsWith('image/')) {
        const img = sharp(await r.body()).rotate();
        await img.clone().resize({ width: 1600, withoutEnlargement: true }).webp({ quality: 78 }).toFile(`${OUT}/${id}.webp`);
        await img.clone().resize({ width: 480, withoutEnlargement: true }).webp({ quality: 70 }).toFile(`${OUT}/t/${id}.webp`);
        saved++; return true;
      }
    } catch { /* retry */ }
  }
  return false;
}

while (queue.length) {
  const url = queue.shift();
  if (seen.has(url)) continue;
  seen.add(url);
  try {
    await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 });
    // scroll slowly so lazy-loaded photos get real addresses
    await page.evaluate(async () => {
      await new Promise((done) => {
        let y = 0;
        const t = setInterval(() => {
          window.scrollBy(0, 700); y += 700;
          if (y > document.body.scrollHeight + 1400) { clearInterval(t); done(); }
        }, 120);
      });
    });
    await page.waitForTimeout(800);

    const links = await page.$$eval('a[href]', (as) => as.map((a) => a.href));
    for (const l of links) {
      const u = l.split('#')[0].split('?')[0];
      if (u.startsWith(BASE) && !seen.has(u) && !queue.includes(u)) queue.push(u);
    }

    const rawTitle = (await page.title()).replace(/^MYLab@SUT\s*-?\s*/, '').trim();
    const title = rawTitle === '' ? 'HOME' : rawTitle;
    const imgs = await page.$$eval('img', (els) => els.map((e) => ({
      src: e.currentSrc || e.src, alt: e.alt || '',
      nav: !!e.closest('header, nav, [role=banner], [role=navigation]'),
    })));
    const live = imgs.filter((i) => /sitesv-images-rt|googleusercontent\.com/.test(i.src) && !i.nav && !ICONS.has(i.alt)).map((i) => i.src);
    const ids = expected[title];
    if (!ids) { console.log(`- ${title}: not in the export (${live.length} photos), skipped`); continue; }
    if (ids.length === 0) { console.log(`- ${title}: no photos`); continue; }
    if (live.length < ids.length) {
      problems.push(`${title}: expected ${ids.length} photos, found ${live.length}`);
      console.log(`! ${title}: expected ${ids.length}, found ${live.length}`);
      continue;
    }
    const use = live.slice(live.length - ids.length); // ignore any extra photos before the content
    let fail = 0;
    for (let i = 0; i < ids.length; i++) if (!(await save(ids[i], use[i]))) fail++;
    console.log(`${fail ? '!' : '✓'} ${title}: ${ids.length} photos${fail ? `, ${fail} failed` : ''}`);
    if (fail) problems.push(`${title}: ${fail} photos failed to download`);
  } catch (e) {
    problems.push(`${url}: ${e.message.split('\n')[0]}`);
    console.log(`! ${url}: ${e.message.split('\n')[0]}`);
  }
}
await browser.close();

const allIds = Object.keys(JSON.parse(readFileSync('scripts/image-manifest.json', 'utf8'))); // photos the site actually uses
const missing = allIds.filter((id) => !have(id));
console.log(`\nSaved ${saved}, already had ${skipped}. Still missing: ${missing.length} of ${allIds.length}.`);
if (problems.length) { writeFileSync('scripts/image-problems.txt', problems.join('\n') + '\n'); console.log('Details: scripts/image-problems.txt'); }
