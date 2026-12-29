# AI hand-off: MYLab@SUT website (read this first)

Purpose: lets a new AI chat continue this project with no loss of context.
Last updated: 27 Dec 2026. The repository is the truth where this file differs.

## 1. Project
- Website of MYLab, Molecular Biotechnology Laboratory, Suranaree University of Technology, Thailand (PI Prof. Montarop Yamabhai, est. 2004). Moved from Google Sites.
- Live: https://mylabsut.github.io · Repository: `mylabsut/mylabsut.github.io` (personal account `mylabsut`).
- Research profile repository: `montarop_yamabhai`; its `data.json` holds publications and Google Scholar numbers.
- Public contact: montarop@sut.ac.th, +6644 223358.

## 2. Working with the owner
- Not a developer. Windows, Chrome, GitHub Codespaces; Pages CMS (app.pagescms.org) for some text.
- Deliver finished files as `update.zip` with repository paths, then one command:
```bash
git pull && unzip -o update.zip && rm update.zip && npm ci --silent && npm run build && git add src public AI-HANDOFF.md tools && git commit -m "MESSAGE" && git push
```
- Zip goes into the Explorer panel; commands go in the Terminal. Then wait for the green tick in Actions and press Ctrl+Shift+R.
- Short, simple English.

## 3. Stack and files
Astro 5 + Tailwind v4, Node 22, GitHub Pages via `.github/workflows/deploy.yml` (on push and every Tuesday). Do not run `npx @astrojs/upgrade`.

| Content | Files |
|---|---|
| News (awards, celebrations, participations, papers) | `src/content/news/*.md` |
| Research, protocols, blog | `src/content/{projects,protocols,blog}/*.md` |
| Field rules | `src/content.config.ts` |
| People | `src/data/people.json` |
| Home text, page photos | `src/data/home.json`, `images.json` |
| Publications (automatic, do not edit here) | `src/data/publications.json`, `metrics.json` |
| Menu, footer, banners | `src/layouts/Base.astro`, `public/banners/` |
| Colours | `src/styles/global.css`: gold `#fdb90a`, orange `#fd4f01`, ink `#121212`, paper `#fbfaf7` |
| Photos | `public/img/` (1600 px) and `public/img/t/` (480 px), `.webp`, same name |

Galleries are built from news posts that have `sections`.

## 4. Award post style (current)
Replaces the earlier one-sentence-only award rule. One post per award; update an existing one.
1. IAT congratulation banner in the body, at the top, and as `cover`.
2. `## The award`: name, programme, university, award, event, place, dates; title; authors (superscript numbers, * corresponding); two or three plain sentences.
3. `## Congratulations` from MYLab@SUT.
4. `## Best wishes`.
5. `links`: "IAT announcement on Facebook" with the IAT link.
6. `highlights`: 5 to 6 pictures, certificates included. No `certificates` field. No close-up crops.

Models: `tsb-2026-bronze-medal.md`, `orchid-symposium-2026-young-best-poster.md`.

## 5. Other content
- Celebrations, participations: one-sentence caption, 5 to 10 highlights, full album in `sections`.
- Papers: `tools/paper-post-template.md`; progress in `tools/papers-todo.md` and `paper-audit-batch1.md`.
- Blog, protocols: plain language, clear headings; never invent values.
- Never invent names, dates, affiliations or links. Do not identify people from faces.

## 6. Design decisions
- Brand link opens `/about/`; "Home" is in the menu.
- Plain logo in header and footer; round logo as favicon.
- Footer: copyright "MY Lab SUT", version line and site editor credit. Keep as is.

## 6b. Post details and sharing
- `src/components/PostMeta.astro` shows author, published and updated dates, reading time and share buttons on news, blog, protocol and research pages.
- Team names and roles: `src/data/team.json`. Post field `author:` takes admin (default), founder, ceo, moderator, editor, news or lab.
- Dates come from Git history (needs `fetch-depth: 0`); `published:` and `updated:` override.
- News feed: `/rss.xml`.
- When committing, also add `.github` and `.pages.yml` if changed.

## 6c. Search, dark mode, statistics, comments, Thai
- Search: `src/pages/search.astro` with `search.json.ts`.
- Dark mode: header button; styles at the end of `global.css`.
- Statistics (GoatCounter) and comments (giscus): off until their codes are in `src/data/site.json`.
- Thai: one overview page, `src/pages/th/index.astro`, plus a Google machine-translation link. Not a full translation.

## 6d. Added 27 Dec 2026
- Ticker, article sidebar, Monti (search helper, not AI): `src/components/`.
- Events: `src/data/events.json` items `{ "date": "YYYY-MM-DD", "time": "", "title": "", "place": "" }`.
- Privacy, terms (draft) and sitemap pages; social links and GoatCounter code (`mylab`) in `src/data/site.json`.
- Comments now use Hypothesis plus email (giscus removed).
- Logins and roles: use Pages CMS email invitations; per-content roles need Pages CMS Pro. The site itself has no sign-up.

## 6e. Later changes, 27 Dec 2026
- Ticker with Thailand date and time: home page only, below the banner.
- Breadcrumbs: `src/components/Breadcrumbs.astro`.
- `/events/` embeds Google Calendar; IDs in `calendars` in `src/data/site.json`. Only public calendars show.
- Footer holds all page and social links above the credit line.

## 6f. Events, views, icons
- `src/lib/calendar.ts` reads the public Google Calendar at build time and creates `/events/<id>/` pages and the sidebar list. The site rebuilds every 3 hours.
- Repeating events show only their first date.
- View counts come from GoatCounter (needs visitor counts enabled in its settings).
- Social icons: `Icon.astro` with Font Awesome Free (CC BY 4.0).

## 7. Open items
- Terms need approval.
- A Thai speaker should check the Thai page.
- Add names for CEO, moderator, editor, news manager and lab manager.
- Orchid post: affiliations 1 to 5 are not listed yet.
- TSB post: confirm co-author spellings (read from a poster photo).
- Orchid post: research description was written from the title; Bir to check.
- Many posts lack an exact `date:`.
- Check with the PI which "current" members have finished.
- Personal photos and quotes need the person's consent.
- Pages CMS may drop fields missing from `.pages.yml`.

## 8. Lessons
- Join a destructive command to the next with `&&`.
- `npm run dev` blocks the terminal; open a new one with `+`.
- Browser upload is limited to 100 files; use Codespaces.
- Old Google image links expired; the migration downloader is `scripts/fetch-images-browser.mjs` (needs Playwright; used once).

## Important Links page
- `/links/`: `src/pages/links.astro`, entries in `src/data/links.json`. structuralbiology.org stays first. Linked in Resources menu, footer and sitemap.
- Cards: `src/components/LinkCard.astro`. Logos and preview pictures: `node tools/link-previews.mjs` saves them to `public/links/`. Resources has a mega menu in `Base.astro`.

## 6g. 28 Dec 2026
- "Important Links" renamed to "Useful Links" (address still `/links/`).
- Poster blog: text added below the old infographic.
- Alumni and Collaboration pages link to the profile form https://forms.gle/Vxa8WYqKqtkrisND6 (responses are added to `people.json` by hand, only with consent).
- 28 Dec 2026, later: new profile form link; poster blog replaced with the owner's long article (unconfirmed references removed; Or 2015 link still to check).

## 6g. 28 Dec 2026
- `public/js/brand.js` colours "MY" and highlights the PI's name on all pages and `/profile/`.
- Write the lab name with a capital Y: Molecular BiotechnologY Laboratory.
- About page has a logo story (`#logo`). The four short tails are p3 (pIII), corrected by the owner.
- Useful Links: new group "Virtual labs and simulations" (protocols.io moved there).

## 9. Legal and accessibility update (29 Dec 2026)
- YouTube and Google Calendar load on click. Switch: `clickToLoad` in `src/data/site.json`. Use `data-embed`, not `src`, on new iframes.
- Privacy page rewritten (draft, needs PI approval and a Thai check).
- Every new content image needs alt text.
- No cookie banner or refund policy: no advertising cookies, nothing sold. Recheck if that changes.
