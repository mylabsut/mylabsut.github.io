import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const link = z.object({ label: z.string(), url: z.string() });

const news = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/news' }),
  schema: z.object({
    title: z.string(),
    category: z.enum(['awards', 'celebrations', 'participations', 'papers']),
    date: z.coerce.date().optional(),        // exact day, e.g. 2026-03-14 (optional)
    year: z.number().optional(),             // used when only the year is known
    summary: z.string().optional(),
    cover: z.string().optional(),            // image id (file name in public/img without .webp)
    certificate: z.string().optional(),      // image id of the award certificate (awards posts)
    certificates: z.array(z.string()).default([]), // several certificates (e.g. two winners at one event)
    highlights: z.array(z.string()).default([]), // 5-10 best photo ids shown on the news post; full album stays in Galleries
    links: z.array(link).default([]),
    sections: z.array(z.object({ title: z.string(), images: z.array(z.string()) })).default([]),
    // Papers only: shown as a synopsis block on the post page
    paper: z.object({
      authors: z.string(),
      firstAuthor: z.string().optional(),
      correspondingAuthor: z.string().optional(),
      collaboration: z.array(z.string()).default([]), // labs / institutions with country
      journal: z.string(),
      doi: z.string().optional(),
      graphicalAbstract: z.string().optional(), // image id in public/img (without .webp)
      keyPoints: z.array(z.string()).default([]), // 3-6 short bullets = "highlights"
    }).optional(),
  }),
});

const projects = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/projects' }),
  schema: z.object({
    title: z.string(), summary: z.string(), order: z.number(),
    cover: z.string().optional(), resources: z.array(link).default([]),
  }),
});

const protocols = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/protocols' }),
  schema: z.object({ title: z.string(), summary: z.string(), cover: z.string().optional(), hero: z.string().optional() }),
});

const blog = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/blog' }),
  schema: z.object({ title: z.string(), summary: z.string().optional(), cover: z.string().optional() }),
});

export const collections = { news, projects, protocols, blog };
