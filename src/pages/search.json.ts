import { getCollection } from 'astro:content';
const plain = (s = '') => s.replace(/!\[[^\]]*\]\([^)]*\)/g, ' ').replace(/[#*_>`\[\]]/g, '').replace(/\s+/g, ' ').trim();
export async function GET() {
  const sets = [['news', 'News'], ['projects', 'Research'], ['protocols', 'Protocol'], ['blog', 'Blog']] as const;
  const out = [];
  for (const [c, type] of sets) for (const p of await getCollection(c)) {
    const d: any = p.data;
    out.push({ type, title: d.title, url: `/${c}/${p.id}/`, summary: d.summary ?? '', text: plain(`${d.paper?.authors ?? ''} ${p.body ?? ''}`) });
  }
  return new Response(JSON.stringify(out));
}
