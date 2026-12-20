// Pulls the publication list and Google Scholar numbers that the
// montarop_yamabhai repository already keeps up to date, so you maintain them in ONE place.
// Usage: npm run publications        (also runs in the deploy workflow)
import { writeFileSync } from 'node:fs';

const URL = 'https://raw.githubusercontent.com/mylabsut/montarop_yamabhai/main/data.json';
try {
  const res = await fetch(URL);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const data = await res.json();
  if (!Array.isArray(data.publications) || data.publications.length < 10) {
    throw new Error('unexpected data.json shape, keeping the committed copy');
  }
  writeFileSync('src/data/publications.json', JSON.stringify(data.publications));
  writeFileSync('src/data/metrics.json', JSON.stringify({ ...data.metrics, updated: data.updated }, null, 1));
  console.log(`Synced ${data.publications.length} publications (profile updated ${data.updated}).`);
} catch (err) {
  console.warn(`Could not sync publications (${err.message}). Using the committed copy.`);
}
