// Usage: ORCID=0000-0000-0000-0000 node scripts/fetch-publications.mjs
import { writeFileSync } from 'node:fs';

const orcid = process.env.ORCID;
if (!orcid) { console.log('ORCID not set, keeping existing publications.json'); process.exit(0); }

const url = `https://api.openalex.org/works?filter=author.orcid:https://orcid.org/${orcid}&per-page=200&sort=publication_year:desc`;
const res = await fetch(url);
if (!res.ok) throw new Error(`OpenAlex error ${res.status}`);
const { results } = await res.json();

const pubs = results.filter(w => w.title).map(w => ({
  title: w.title,
  year: w.publication_year,
  doi: w.doi,
  journal: w.primary_location?.source?.display_name ?? '',
  authors: w.authorships.map(a => a.author.display_name),
  cited: w.cited_by_count,
}));
writeFileSync('src/data/publications.json', JSON.stringify(pubs, null, 2));
console.log(`Saved ${pubs.length} publications`);
