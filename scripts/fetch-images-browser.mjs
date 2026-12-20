// Downloads the site's photos by visiting the LIVE Google Site in a headless browser.
// (The picture links saved in the original export have expired, so they cannot be used.)
//
//   npm install --no-save playwright
//   npx playwright install --with-deps chromium
//   node scripts/fetch-images-browser.mjs
//
// People pages are matched by NAME and saved as public/img/p-<name>.webp (people.json is updated).
// Safe to re-run: photos that already exist in public/img are skipped.
// To re-download (overwrite) the photos of particular pages:
//   FORCE="Current Members,Alumni Members" node scripts/fetch-images-browser.mjs
// To re-download EVERY page's photos (after the logo fix):
//   FORCE=ALL node scripts/fetch-images-browser.mjs
import { chromium } from 'playwright';
import sharp from 'sharp';
import { readFileSync, existsSync, mkdirSync, writeFileSync } from 'node:fs';

// Every Google page also contains the lab LOGO as an extra image. If it is counted as a photo, every photo on
// that page shifts by one and the logo is saved as a photo. We recognise it by its look and leave it out.
const LOGO = JSON.parse(readFileSync('scripts/logo-fingerprint.json', 'utf8'));
const logoCache = new Map();
async function isLogo(url) {
  if (logoCache.has(url)) return logoCache.get(url);
  let res = false;
  try {
    const r = await ctx.request.get(url, { headers: { referer: 'https://sites.google.com/' } });
    if (r.ok() && (r.headers()['content-type'] || '').startsWith('image/')) {
      const px = await sharp(await r.body()).flatten({ background: '#000' }).resize(32, 32, { fit: 'fill' }).greyscale().raw().toBuffer();
      let d = 0; for (let i = 0; i < LOGO.length; i++) d += Math.abs(px[i] - LOGO[i]);
      res = d / LOGO.length < 12;
    }
  } catch { /* treat as photo */ }
  logoCache.set(url, res); return res;
}

const BASE = 'https://sites.google.com/view/mylabatsut/';
const OUT = 'public/img';
const expected = JSON.parse(readFileSync('scripts/page-images.json', 'utf8')); // page title -> photo ids in order
const PEOPLE_PAGES = { 'Current Members': 'current', 'Alumni Members': 'alumni', Collaboration: 'collab', 'Visiting Students': 'collab', 'Invited Speakers': 'collab' };
const people = JSON.parse(readFileSync('src/data/people.json', 'utf8'));
let peopleChanged = false;
const norm = (n) => n.toLowerCase().replace(/\s+/g, ' ').trim();
const slug = (n) => n.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const FORCE_ALL = (process.env.FORCE || '').split(',').map((x) => x.trim()).includes('ALL');
const FORCE = new Set((process.env.FORCE || '').split(',').map((s) => s.trim()).filter(Boolean));
mkdirSync(`${OUT}/t`, { recursive: true });
const ICONS = new Set(['Email', 'Facebook', 'Link', 'LinkedIn', 'Phone number']);
const have = (id) => existsSync(`${OUT}/${id}.webp`) && existsSync(`${OUT}/t/${id}.webp`);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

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

async function save(id, url, force) {
  if (!force && have(id)) { skipped++; return true; }
  for (let attempt = 0; attempt < 5; attempt++) {
    await sleep(attempt ? 3000 * attempt : 250);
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
      w: Math.round(e.getBoundingClientRect().width),   // rendered width: social/phone icons are tiny
    })));
    // keep real photos only: not in the menu, not a named icon, and not a tiny icon-sized image
    const live = imgs
      .filter((i) => /sitesv-images-rt|googleusercontent\.com/.test(i.src) && !i.nav && !ICONS.has(i.alt) && i.w >= 80)
      .map((i) => i.src);
    if (PEOPLE_PAGES[title]) {
      // People pages: pair every photo with the NAME heading next to it, so the layout order cannot shift faces.
      const seq = await page.evaluate(() => {
        const out = [];
        for (const e of document.querySelectorAll('img, h1, h2, h3, h4, h5, h6')) {
          if (e.tagName === 'IMG') {
            const src = e.currentSrc || e.src, w = e.getBoundingClientRect().width;
            if (w >= 80 && /sitesv-images-rt|googleusercontent\.com/.test(src) && !e.closest('header, nav, [role=banner], [role=navigation]')) out.push({ t: 'img', src });
          } else {
            const text = e.innerText.replace(/\s+/g, ' ').trim();
            if (text) out.push({ t: 'h', text });
          }
        }
        return out;
      });
      const status = PEOPLE_PAGES[title];
      const group = people.filter((p) => p.status === status);
      const byName = new Map(group.map((p) => [norm(p.name), p]));
      const pairing = (mode) => {            // 'next': photo then name   'prev': name then photo
        const pairs = []; let pend = null, last = null, used = true;
        for (const it of seq) {
          if (mode === 'next') { if (it.t === 'img') pend = it.src; else if (pend) { pairs.push([it.text, pend]); pend = null; } }
          else if (it.t === 'h') { last = it.text; used = false; } else if (last && !used) { pairs.push([last, it.src]); used = true; }
        }
        return pairs.filter(([n]) => byName.has(norm(n)));
      };
      const a = pairing('next'), b = pairing('prev');
      const best = a.length >= b.length ? a : b;
      console.log(`${title}: ${best.length} people matched by name (${a.length === best.length ? 'photo before name' : 'photo after name'})`);
      const seen = new Set();
      for (const [name, src] of best) {
        const person = byName.get(norm(name));
        if (seen.has(person.name)) continue; seen.add(person.name);
        const id = `p-${slug(person.name)}`;
        if (await save(id, src, true)) { if (person.photo !== id) { person.photo = id; peopleChanged = true; } console.log(`   ✓ ${person.name}`); }
        else { problems.push(`${person.name}: photo failed to download`); console.log(`   ! ${person.name}: download failed`); }
      }
      for (const p of group) if (!seen.has(p.name)) console.log(`   - ${p.name}: no photo on the live page`);
      continue;
    }
    const ids = expected[title];
    if (!ids) { console.log(`- ${title}: not in the export (${live.length} photos), skipped`); continue; }
    if (ids.length === 0) { console.log(`- ${title}: no photos`); continue; }
    if (live.length < ids.length) {
      problems.push(`${title}: expected ${ids.length} photos, found ${live.length}`);
      console.log(`! ${title}: expected ${ids.length}, found ${live.length}, skipped`);
      continue;
    }
    let list = live;
    if (live.length > ids.length) {
      list = [];
      for (const u of live) if (!(await isLogo(u))) list.push(u);
      const dropped = live.length - list.length;
      if (dropped) console.log(`   (${title}: ${dropped} logo image(s) left out)`);
      if (list.length < ids.length) list = live;   // safety: never drop real photos
    }
    const exact = list.length === ids.length;
    if (!exact) { problems.push(`${title}: expected ${ids.length}, found ${list.length} (used the last ${ids.length}; check this page's photos)`); }
    const use = list.slice(list.length - ids.length);
    const force = FORCE_ALL || FORCE.has(title);
    let fail = 0;
    for (let i = 0; i < ids.length; i++) if (!(await save(ids[i], use[i], force))) fail++;
    console.log(`${fail ? '!' : exact ? '✓' : '~'} ${title}: ${ids.length} photos${exact ? '' : ` (page had ${live.length}, please check)`}${fail ? `, ${fail} failed` : ''}`);
    if (fail) problems.push(`${title}: ${fail} photos failed to download`);
  } catch (e) {
    problems.push(`${url}: ${e.message.split('\n')[0]}`);
    console.log(`! ${url}: ${e.message.split('\n')[0]}`);
  }
}
await browser.close();
if (peopleChanged) { writeFileSync('src/data/people.json', JSON.stringify(people, null, 1)); console.log('people.json updated with the new photo ids.'); }

const allIds = Object.keys(JSON.parse(readFileSync('scripts/image-manifest.json', 'utf8'))); // photos the site actually uses
const missing = allIds.filter((id) => !have(id));
console.log(`\nSaved ${saved}, already had ${skipped}. Still missing: ${missing.length} of ${allIds.length}.`);
if (problems.length) { writeFileSync('scripts/image-problems.txt', problems.join('\n') + '\n'); console.log('Details: scripts/image-problems.txt'); }
