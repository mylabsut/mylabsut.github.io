# MYLab@SUT website (Astro + Tailwind)

Replacement for https://sites.google.com/view/mylabatsut/home, hosted free on GitHub Pages at
**https://mylabsut.github.io**. Your existing `montarop_yamabhai` repository is untouched and keeps
working at https://mylabsut.github.io/montarop_yamabhai/ (this site links to it and reads its publication data).

## 1. First-time setup (about 20 minutes)

1. **Create the repository.** On GitHub, signed in as `mylabsut`, create a *public* repository named exactly
   `mylabsut.github.io`. (`mylabsut` is a personal account, so this name gives you the root address.)
2. **Get the pictures** (they are not in this zip, see MIGRATION-NOTES.md):
   ```bash
   npm install
   npm run images        # downloads ~600 photos from the old Google Site, shrinks them to public/img
   ```
   If a few fail, they are listed in `scripts/image-failures.txt`. Save those by hand as `public/img/<id>.webp`.
3. **Preview:** `npm run dev` then open http://localhost:4321
4. **Publish:**
   ```bash
   git init && git add . && git commit -m "MYLab website"
   git branch -M main
   git remote add origin https://github.com/mylabsut/mylabsut.github.io.git
   git push -u origin main
   ```
5. On GitHub: **Settings, Pages, Build and deployment, Source: GitHub Actions**. Open the **Actions** tab;
   the first deploy takes about 2 minutes.

## 2. Everyday editing (no coding needed)

Open a file on github.com, click the pencil icon, edit, **Commit changes**. The site rebuilds itself.

| To change | Edit |
|---|---|
| Add a news post / album | New file in `src/content/news/` (copy an existing one). Photos: put `.webp` files in `public/img/` and list their names (without `.webp`) under `sections:` |
| People | `src/data/people.json`. Move someone to alumni by changing `"status": "current"` to `"alumni"` |
| Research pages | `src/content/projects/*.md` |
| Protocols / blog | `src/content/protocols/`, `src/content/blog/` |
| Home page text | `src/data/home.json` (wording) and `src/pages/index.astro` (layout) |
| Contact details | `src/pages/contact.astro`, `src/lib/util.ts` (email) |

News categories: `awards`, `celebrations`, `participations`, `papers`. Add a year with `year: 2026`.
Posts without a year sort to the end.

## 3. Publications and metrics

They come from the `montarop_yamabhai` repository (`data.json`), so you only update Scholar numbers in one place.
The deploy workflow fetches them every build and every Tuesday morning. Run `npm run publications` to refresh locally.

## 4. Colours and logo

Brand colours are set in `src/styles/global.css` (`@theme`). Logos are in `public/brand/`, favicon in `public/`.

## 5. Custom domain (optional)

Ask SUT IT for a CNAME from a subdomain (for example `mylab.sut.ac.th`) to `mylabsut.github.io`.
Then add a file `public/CNAME` containing that name, set it in Settings, Pages, and change `site` in `astro.config.mjs`.

## 6. Retiring the Google Site

Google Sites cannot redirect. Add a "We have moved" banner with the new link on the old home page,
keep it for a few months, then unpublish it. Update the link in the old Google Site embed of the profile page too.


## Award news posts (short, with certificate)
A post can show only a one-sentence caption, the certificate and 5 to 10 highlight photos (front-matter `certificate` and `highlights`); the full album lives on the Galleries page (`/galleries/<post>/`). Copy `tools/award-post-template.md` for each new award.
