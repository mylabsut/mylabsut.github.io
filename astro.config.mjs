import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';
import sitemap from '@astrojs/sitemap';

// Adds loading="lazy" to every image written in Markdown.
function rehypeLazyImages() {
  return (tree) => {
    const walk = (n) => {
      if (n.type === 'element' && n.tagName === 'img') {
        n.properties = { loading: 'lazy', decoding: 'async', ...n.properties };
      }
      n.children?.forEach(walk);
    };
    walk(tree);
  };
}

// User site: the repository must be named  mylabsut.github.io
// (the existing "montarop_yamabhai" repository keeps working at /montarop_yamabhai/).
// Using a custom domain later? Change `site` to it and add public/CNAME.
export default defineConfig({
  site: 'https://mylabsut.github.io',
  trailingSlash: 'always',
  integrations: [sitemap()],
  markdown: { rehypePlugins: [rehypeLazyImages] },
  vite: { plugins: [tailwindcss()] },
});
