import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const link = z.object({ label: z.string(), url: z.string() });
// optional on every post: author role (see src/data/team.json) and date overrides
const meta = { author: z.string().optional(), published: z.coerce.date().optional(), updated: z.coerce.date().optional() };

const news = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/news' }),
  schema: z.object({ ...meta,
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
    paper: z.object({
      firstAuthor: z.string().optional(),
      correspondingAuthor: z.string().optional(),
      collaboration: z.array(z.string()).default([]),
      journal: z.string().optional(),
      doi: z.string().optional(),
      authors: z.string().optional(),
      graphicalAbstract: z.string().optional(),   // image id in public/img (optional)
      keyPoints: z.array(z.string()).default([]),
    }).optional(),
    sections: z.array(z.object({ title: z.string(), images: z.array(z.string()) })).default([]),
  }),
});

const projects = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/projects' }),
  schema: z.object({ ...meta,
    title: z.string(), summary: z.string(), order: z.number(),
    cover: z.string().optional(), resources: z.array(link).default([]),
  }),
});

const protocols = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/protocols' }),
  schema: z.object({ ...meta, title: z.string(), summary: z.string(), cover: z.string().optional(), hero: z.string().optional() }),
});

const blog = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/blog' }),
  schema: z.object({ ...meta, title: z.string(), summary: z.string().optional(), cover: z.string().optional() }),
});

export const collections = { news, projects, protocols, blog };
