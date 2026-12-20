export const img = (id: string) => `/img/${id}.webp`;
export const thumb = (id: string) => `/img/t/${id}.webp`;
export const CATS: Record<string, string> = {
  awards: 'Awards', celebrations: 'Celebrations', participations: 'Participations', papers: 'Papers',
};
export const PROFILE = 'https://mylabsut.github.io/montarop_yamabhai/';
export const EMAIL = 'montarop@sut.ac.th';
// Dates: use `date: 2026-03-14` in a post's header for an exact day, or just `year: 2026`.
export const postDate = (d: any): Date | null => d.date ?? (d.year ? new Date(Date.UTC(d.year, 0, 1)) : null);
export const yearOf = (d: any): number | null => (d.date ? d.date.getUTCFullYear() : d.year ?? null);
export const dateLabel = (d: any): string =>
  d.date ? d.date.toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' }) : d.year ? String(d.year) : '';
// newest first; posts without any date go last
export const byDate = (a: any, b: any) => (postDate(b.data)?.getTime() ?? 0) - (postDate(a.data)?.getTime() ?? 0) || a.data.title.localeCompare(b.data.title);
export const byYear = byDate;
export const photoCount = (d: any): number => d.sections.reduce((n: number, s: any) => n + s.images.length, 0);
export const DOT: Record<string, string> = { awards: 'bg-gold', celebrations: 'bg-sun', participations: 'bg-ink', papers: 'bg-mute' };
export const initials = (n: string) =>
  n.replace(/^(Prof\.|Dr\.|Mr\.|Ms\.|Mrs\.)\s*/, '').split(' ').map((w) => w[0]).slice(0, 2).join('');
