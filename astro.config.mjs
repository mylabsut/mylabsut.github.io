import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';
import sitemap from '@astrojs/sitemap';

// EDIT: your GitHub Pages address. Custom domain? Use it and delete `base`.
// User/org site (mylab-sut.github.io): no base needed.
// Project site (user.github.io/repo): set base: '/repo'
export default defineConfig({
  site: 'https://mylab-sut.github.io',
  // base: '/repo',
  integrations: [sitemap()],
  vite: { plugins: [tailwindcss()] },
});
