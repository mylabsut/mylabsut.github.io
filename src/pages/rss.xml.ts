import { getCollection } from 'astro:content';
import { byDate } from '../lib/util';
const x = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
export async function GET({ site }: { site: URL }) {
  const posts = (await getCollection('news')).sort(byDate).slice(0, 30);
  const items = posts.map((p) => {
    const url = new URL(`/news/${p.id}/`, site).href;
    return `<item><title>${x(p.data.title)}</title><link>${url}</link><guid>${url}</guid><description>${x(p.data.summary ?? '')}</description></item>`;
  }).join('');
  return new Response(`<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>MYLab@SUT News</title><link>${site.href}</link><description>News from MYLab, Suranaree University of Technology</description>${items}</channel></rss>`, { headers: { 'Content-Type': 'application/rss+xml' } });
}
