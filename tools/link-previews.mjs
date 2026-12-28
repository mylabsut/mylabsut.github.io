// Saves a logo and a preview picture for every site in src/data/links.json.
// Run: node tools/link-previews.mjs        (add --fresh to download all again)
import { readFile, writeFile, mkdir, access } from 'node:fs/promises';
const data = JSON.parse(await readFile('src/data/links.json', 'utf8'));
const all = [data.featured, ...data.groups.flatMap((g) => g.links)];
await mkdir('public/links', { recursive: true });
const fresh = process.argv.includes('--fresh');
const slug = (s) => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const exists = (f) => access(f).then(() => true, () => false);

async function save(url, file, type, tries) {
  if (!fresh && (await exists(file))) return true;
  for (let i = 0; i < tries; i++) {
    try {
      const r = await fetch(url, { signal: AbortSignal.timeout(20000) });
      if (r.ok && (r.headers.get('content-type') ?? '').startsWith(type)) {
        await writeFile(file, Buffer.from(await r.arrayBuffer()));
        return true;
      }
    } catch {}
    if (i < tries - 1) await new Promise((s) => setTimeout(s, 5000));
  }
  return false;
}

const missing = [];
await Promise.all(all.map(async (l) => {
  const id = slug(l.name);
  const icon = await save(`https://www.google.com/s2/favicons?sz=128&domain_url=${encodeURIComponent(l.url)}`, `public/links/${id}-icon.png`, 'image/', 2);
  // The screenshot service sends a GIF while it is still working, so only a JPEG is kept.
  const shot = await save(`https://s.wordpress.com/mshots/v1/${encodeURIComponent(l.url)}?w=640&h=400`, `public/links/${id}-shot.jpg`, 'image/jpeg', 8);
  if (!icon || !shot) missing.push(`${l.name}${icon ? '' : ' (logo)'}${shot ? '' : ' (picture)'}`);
}));
console.log(missing.length ? `Not saved yet: ${missing.join(', ')}` : 'All logos and pictures saved.');
