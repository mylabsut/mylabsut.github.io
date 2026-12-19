import type { ImageMetadata } from 'astro';
type Mod = { default: ImageMetadata };
const EXT = '{jpg,jpeg,png,webp,JPG,JPEG,PNG,WEBP}';

const gallery = import.meta.glob<Mod>('/src/assets/gallery/*/*.{jpg,jpeg,png,webp,JPG,JPEG,PNG,WEBP}', { eager: true });
const people = import.meta.glob<Mod>('/src/assets/people/*.{jpg,jpeg,png,webp,JPG,JPEG,PNG,WEBP}', { eager: true });
const news = import.meta.glob<Mod>('/src/assets/news/*.{jpg,jpeg,png,webp,JPG,JPEG,PNG,WEBP}', { eager: true });
const insp = import.meta.glob<Mod>('/src/assets/inspirations/*.{jpg,jpeg,png,webp,JPG,JPEG,PNG,WEBP}', { eager: true });

export const slugify = (name: string) =>
  name.replace(/^(Prof\.|Dr\.|Mr\.|Ms\.|Mrs\.)\s+/i, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

const byFile = (g: Record<string, Mod>, file?: string) => {
  if (!file) return undefined;
  const hit = Object.entries(g).find(([p]) => p.split('/').pop()!.toLowerCase() === file.toLowerCase());
  return hit?.[1].default;
};
const byStem = (g: Record<string, Mod>, stem: string) => {
  const hit = Object.entries(g).find(([p]) => p.split('/').pop()!.replace(/\.[^.]+$/, '').toLowerCase() === stem);
  return hit?.[1].default;
};

export const albumPhotos = (slug: string) =>
  Object.entries(gallery)
    .filter(([p]) => p.includes(`/gallery/${slug}/`))
    .sort(([a], [b]) => a.localeCompare(b))
    .map(([p, m]) => ({ img: m.default, alt: p.split('/').pop()!.replace(/\.[^.]+$/, '').replace(/[-_]+/g, ' ') }));
export const allPhotos = () =>
  Object.entries(gallery).sort(([a], [b]) => b.localeCompare(a)).map(([p, m]) => ({ img: m.default, alt: p.split('/').pop()!.replace(/\.[^.]+$/, '').replace(/[-_]+/g, ' ') }));
export const personPhoto = (name: string) => byStem(people, slugify(name));
export const newsPhoto = (file?: string) => byFile(news, file);
export const inspirationPhoto = (file?: string) => byFile(insp, file);
