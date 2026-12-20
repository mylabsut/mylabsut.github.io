# AI hand-off: MYLab@SUT website (read this first)

Purpose: lets a new AI chat continue this project with no loss of context.
Last updated: 20 Dec 2026 (end of 2nd working session).

## How to start the new chat
1. Upload: this file, and a ZIP of the repo (GitHub, Code, Download ZIP; photos in `public/img` can be left out to keep it small).
2. Paste this prompt:
   > Read AI-HANDOFF.md fully. You are continuing my MYLab@SUT website project. Summarise the current status in 5 lines, then ask me what to do next. Give me copy-paste commands and tell me exactly where to type them.

## 1. Goal and people
Move the Google Site https://sites.google.com/view/mylabatsut/home (Molecular Biotechnology Laboratory "MYLab", Suranaree University of Technology, Thailand, PI Prof. Montarop Yamabhai, est. 2004) to a fast static site on GitHub Pages with Astro + Tailwind.
The owner is not a developer: Windows + Chrome, works in GitHub Codespaces in the browser. Give short numbered steps, one command block at a time, and say which panel to type in.

## 2. Accounts and URLs
- GitHub account: `mylabsut` (a PERSONAL account, not an organisation).
- Site repo: `mylabsut.github.io` (public) published at https://mylabsut.github.io (root, no base path). Pages source = GitHub Actions.
- Research profile repo (separate, pre-existing): renamed to **`montarop_yamabhai`**, live at https://mylabsut.github.io/montarop_yamabhai/ (the old name `mylab-profile` is dead). Its `data.json` holds the publication list and Google Scholar numbers.
- Public email on the old site: montarop@sut.ac.th, tel +6644 223358. Old lab site mentioned: mylab.sut.ac.th.

## 3. Stack and conventions
Astro 5 (static), Tailwind v4 (`@tailwindcss/vite`, `@tailwindcss/typography`), Node 22, `trailingSlash: 'always'`, sitemap, fonts via fontsource (Bricolage Grotesque, Source Sans 3). No JS framework. Do NOT run `npx @astrojs/upgrade`.
Brand colours from the logo: gold `#fdb90a`, sun orange `#fd4f01`, ink `#121212`, paper `#fbfaf7` (set in `src/styles/global.css` `@theme`).

## 4. File map
| Path | What |
|---|---|
| `src/layouts/Base.astro` | header/nav (dropdowns), page banner band, footer, SEO |
| `src/pages/` | index, projects/, publications, people/ (index, alumni, collaboration), news/ (+category/[cat]), galleries/, protocols/, blog/, inspirations, contact, 404 |
| `src/content/{news,projects,protocols,blog}/*.md` | content collections (schema in `src/content.config.ts`); news posts hold photo albums in front-matter `sections` |
| `src/data/people.json` | all people (`status`: current / alumni / collab) |
| `src/data/publications.json`, `metrics.json` | synced from the profile repo (`scripts/sync-publications.mjs`) |
| `src/data/home.json`, `images.json` | home text; image ids for home/contact/inspirations |
| `src/components/` | Gallery (+ Lightbox), PostCard, PersonCard, PeopleTabs, NewsChips, NewsFeed |
| `public/img/<id>.webp`, `public/img/t/<id>.webp` | photos (1600px) and thumbnails (480px). `<id>` = first 12 hex of sha1 of the original Google image path |
| `public/banners/*.svg` | page banners, chosen by URL in Base.astro (`bannerFor`) |
| `public/brand/`, `favicon.png`, `og.png` | logos made from the user's logo files |
| `scripts/fetch-images-browser.mjs` + `page-images.json` | photo downloader (see 6) |
| `scripts/image-manifest.json` | ids of the 616 photos the site uses (old, expired URLs) |
| `.github/workflows/deploy.yml` | builds on push to main and every Tuesday 04:00 UTC, syncs publications first |
| `tools/` | banner generator and migration scripts (not used by the build) |
| `README.md`, `MIGRATION-NOTES.md` | setup/editing guide; list of data to double-check |

Editing recipes: news post = new file in `src/content/news/` (categories awards, celebrations, participations, papers; optional `year`); move a person to alumni = change `"status"` in people.json.

## 5. What was migrated (source: `combined_output.md`, 37 Google pages)
Home, Research (Phage Display, Enzyme Tech, Anti-inflammation), Publications (now automatic), People (current, alumni, collaboration), News (awards, celebrations, participations, papers), Galleries, Protocols (FBS heat inactivation), Blog, Inspirations, Contact. Small typos were corrected.
Not available in the export (embedded files/videos): paper audio, SynBio summary and video, FBS "General Info", Collaboration "Partners", albums Trainings/Workshops/Meetings/Refreshments/Celebrations. See MIGRATION-NOTES.md.

## 6. Photos: what happened (important)
- Picture links in the export (`sites.google.com/u/0/sitesv-images-rt/...`) are signed, short-lived editor links: 403 outside the user's login. `scripts/download-images.mjs` therefore cannot work.
- Solution: `scripts/fetch-images-browser.mjs` (Playwright). In the terminal: `npm install --no-save playwright`, `npx playwright install --with-deps chromium`, `node scripts/fetch-images-browser.mjs`. It crawls the LIVE public site, matches each page by `<title>` to `scripts/page-images.json`, ignores menu images and icon-sized images (rendered width < 80px), and uses the LAST N photos per page (the first extra large image on each page is the old Google banner, so `~ ... (page had N+1)` lines are expected).
- Re-download specific pages: `FORCE="Current Members,Alumni Members" node scripts/fetch-images-browser.mjs`.
- Bug found and fixed: social/phone icons once shifted the people photos; fixed by the width filter. Status 20 Dec 2026: 616/616 photos present locally in Codespaces. VERIFY the People page faces match the originals.
- **People photos are matched by NAME** (v3 of the script): on Current Members, Alumni Members, Collaboration, Visiting Students and Invited Speakers it pairs each photo with the name heading beside it, saves `public/img/p-<name-slug>.webp` (+ `t/`) and rewrites the `photo` field in `src/data/people.json`. Reason: position-based matching put wrong faces on people (e.g. a man's photo on the PI card). Run: `FORCE="Current Members,Alumni Members,Collaboration,Visiting Students,Invited Speakers" node scripts/fetch-images-browser.mjs`, then hard-refresh the browser (Ctrl+Shift+R). The log prints one line per matched person and lists people with no live photo. If it matches nobody, ask the user for the log and inspect the live DOM.
- Downloads can be throttled by Google (SynBio page has 271 photos): the script pauses and retries; just re-run.

## 7. Page banners
Ten SVG banners (home, research, publications, people, news, blog, galleries, protocols, inspirations, contact) in the logo palette: DNA helix + bacteriophage, hexagon lattice + antibodies, papers + citation bars, avatar network, broadcast rings, ribbons + pen, photo frames, flask/tubes/steps, light bulb + constellation, map pin. Generated by `tools/banners/make.py`; art on the right, text on the left; darkened on mobile via `.banner` in global.css. The old Google banners (colourful stock art) were not reused.

## 7b. News vs Galleries (redesigned 20 Dec 2026)
- **News** (`/news/`, `/news/category/<cat>/`): text-first story feed. Category pills with counts (links, work without JS), a featured latest post, then year groups on a gold timeline line. Components `NewsChips.astro`, `NewsFeed.astro`.
- **Galleries** (`/galleries/`): photo-first album hub of every news post that has `sections` (photos). Search box, type chips (client-side, `aria-pressed`), year dropdown, albums grouped by year ("Date to be added" last), cards show cover, 3 preview thumbs, photo count, type, date and the album caption (= post `summary`). Detail pages are the news post pages.
- **Dates**: post front-matter accepts `date: 2026-03-14` (exact day) or `year: 2026`. Missing dates sort last. Check which posts lack one: `grep -L '^date:' src/content/news/*.md`. Photo-level captions do not exist in the source; only album captions.
- Home page video: iframe now has `referrerpolicy="strict-origin-when-cross-origin"` plus a "Watch it on YouTube" fallback link (the player showed error 153 in the Codespaces preview; the ID `Eeip6NLqI00` was taken from the live Google page and is unverified).
- Header: logo + "MYLab@SUT" links home AND there is a "Home" menu item (user asked about writing "Home"; recommendation was to keep the lab name for brand recognition; can be swapped in `Base.astro` if the user insists).

## 8. Decisions and open data issues
- Years: Google pages had no dates; some posts have no `year` (my-awards, congratulations-dr-sabita-prajapati, farewell-dr-sabita, happy-59th-birthday-ajarn, synbio-challenges-shenzhen). SynBio year conflict (Awards page says 2026, text says 2025).
- People: social icons of non-PI members were template leftovers (dropped); Nguyen Cao Cuong duplicate removed from Alumni; several "current" members have end years already past (Polina, Shrijana, Biru, Chetana, Tanveer, Htet, Myo): ask the PI before moving; "Merilies" corrected to "Marilies"; PDPA consent for photos/quotes is the owner's responsibility.
- Two albums share 44 of 53 photos (Best Oral/Poster vs MY Winners).
- Publication links go to a Google Scholar title search (the data has no DOIs).
- Google Sites cannot redirect: plan = "We have moved" banner on the old site, then unpublish after a few months. The old site's embed of the profile page needs the new URL.

## 9. Mistakes to avoid (learned the hard way)
- Commands must be typed in the Codespaces **Terminal** panel, not the Copilot chat. A running `npm run dev` blocks the terminal: open a new one with `+`.
- Use `&&` between destructive and following commands (an earlier `rm -rf` ran although `unzip` failed).
- Large `public/img` (about 50 MB, 1,200 files): commit with `git add .` from Codespaces or GitHub Desktop; the browser upload limit is 100 files.
- Hidden folders (`.github`) are skipped by drag-and-drop uploads; `deploy.yml` must live at `.github/workflows/deploy.yml`.
- The assistant's own sandbox cannot reach sites.google.com or the GitHub web UI reliably; photo work has to run in the user's Codespaces or PC.

## 10. Status and next steps (20 Dec 2026)
Done: site built (34 pages) and previewed in Codespaces; 616/616 photos downloaded; banners, Home menu item, News feed and Galleries hub prepared in the cumulative zip `site-update-2.zip`; profile repo renamed in code (`montarop_yamabhai`).
Known problems reported by the user after the previous zip: (1) people faces wrong (fix = name-matched downloader above, user must re-run it), (2) YouTube error 153 (fixed in code, re-check on the live github.io site), (3) user's screenshots still showed the OLD header (no Home, no banners), so the earlier update had not been applied.
Ask the user: did `site-update-2.zip` get applied and pushed? Are the People faces now right? Is the Actions run green? Does the live site work on phone?
Candidates for next work: fill `date:`/`year:` on posts (needs the lab's real dates); verify people/alumni photos; alt text for article images; Thai-language version; custom domain (CNAME from SUT IT, `public/CNAME`); Decap CMS for non-coders; recover missing embedded content from the old site; Lighthouse/accessibility pass.

## 11. Session log
- Session 1: scaffold review, full migration from the Google export, deploy workflow, Codespaces setup, photo downloader (expired links, then Playwright version).
- Session 2: profile repo rename, banners (SVG generator in tools/banners), Home menu item, people-photo bug (name-matching downloader), YouTube fix, News feed and Galleries hub redesign, this hand-off update.
