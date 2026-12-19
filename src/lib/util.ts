export const img = (id: string) => `/img/${id}.webp`;
export const thumb = (id: string) => `/img/t/${id}.webp`;
export const CATS: Record<string, string> = {
  awards: 'Awards', celebrations: 'Celebrations', participations: 'Participations', papers: 'Papers',
};
export const PROFILE = 'https://mylabsut.github.io/mylab-profile/';
export const EMAIL = 'montarop@sut.ac.th';
// newest year first; posts without a year go last
export const byYear = (a: any, b: any) => (b.data.year ?? 0) - (a.data.year ?? 0) || a.data.title.localeCompare(b.data.title);
export const initials = (n: string) =>
  n.replace(/^(Prof\.|Dr\.|Mr\.|Ms\.|Mrs\.)\s*/, '').split(' ').map((w) => w[0]).slice(0, 2).join('');
