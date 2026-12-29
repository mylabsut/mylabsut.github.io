# AI hand-off: MYLab@SUT website (read this first)

Purpose: lets a new AI chat continue this project with no loss of context.
Last updated: 29 Dec 2026. The repository is the truth where this file differs.

## 1. Project
- Website of MYLab, Molecular BiotechnologY Laboratory (write the capital Y), Suranaree University of Technology, Thailand. PI Prof. Montarop Yamabhai, est. 2004. Moved from Google Sites.
- Live: https://mylabsut.github.io · Repository: `mylabsut/mylabsut.github.io`.
- Publications and Scholar numbers come from `data.json` in the `montarop_yamabhai` repository.
- Public contact: montarop@sut.ac.th, +6644 223358.

## 2. Working with the owner
- Not a developer. Windows, Chrome, GitHub Codespaces; Pages CMS (app.pagescms.org) for some text.
- Short, simple English. Deliver `update.zip` with repository paths, then one command:
```bash
git pull && unzip -o update.zip && rm update.zip && npm ci --silent && npm run build && git add -A src public tools .github AI-HANDOFF.md .pages.yml && git commit -m "MESSAGE" && git push
```
- Zip goes into the Explorer panel; command goes in the Terminal. Wait for the green tick in Actions, then Ctrl+Shift+R.
- Always start from the current repository, never from memory.

## 3. Stack and files
Astro 5 + Tailwind v4, Node 22, GitHub Pages via `.github/workflows/deploy.yml` (on push and every 3 hours). Do not run `npx @astrojs/upgrade`.

| Content | Files |
|---|---|
| News (awards, celebrations, participations, papers) | `src/content/news/*.md` |
| Research, protocols, blog | `src/content/{projects,protocols,blog}/*.md` |
| Field rules; CMS fields | `src/content.config.ts`; `.pages.yml` (CMS may drop unlisted fields) |
| People; person profile pages | `src/data/people.json`; `profiles.json` + `src/pages/people/[slug].astro` |
| Home text, page photos | `src/data/home.json`, `images.json` |
| Publications (automatic, do not edit) | `src/data/publications.json`, `metrics.json` |
| Settings: social, GoatCounter, calendars, click-to-load | `src/data/site.json` |
| Useful Links (`/links/`) | `src/data/links.json`, `LinkCard.astro`; previews: `node tools/link-previews.mjs` |
| Menu list; menu layout and footer | `src/lib/nav.ts`; `src/layouts/Base.astro` |
| Banners, research profile page | `public/banners/`, `public/profile/index.html` |
| Colours | `src/styles/global.css`: gold `#fdb90a`, orange `#fd4f01`, ink `#121212`, paper `#fbfaf7` |
| Photos | `public/img/` (1600 px) and `public/img/t/` (480 px), `.webp`, same name |

Galleries are built from news posts that have `sections`.

## 4. Features
- `PostMeta.astro`: author, dates (from Git; `published:`/`updated:` override), reading time, share buttons. Names in `team.json`; `author:` is admin (default), founder, ceo, moderator, editor, news or lab.
- Search (`/search/`), dark mode, breadcrumbs, sidebar, RSS (`/rss.xml`), Monti (search helper, not AI).
- Home ticker with Thailand time and pause button.
- Events: public Google Calendar read at build time (`src/lib/calendar.ts`); repeating events show only the first date.
- Comments: Hypothesis (loads on click) or email.
- Views: GoatCounter (`mylab`), no cookies, opt-out on `/privacy/`.
- Thai: one overview page `/th/` plus machine translation.
- `public/js/brand.js` colours "MY" and makes the PI's name bold only (no background). It watches page changes: keep `re.lastIndex = 0` before matching (without it, pages froze; fixed 29 Dec 2026).
- Menu list is in `src/lib/nav.ts`; the header and `/sitemap/` are both built from it.
- Join page `/join/`; About page has the logo story (`#logo`; the four short tails are p3, pIII).
- Alumni/collaborator form: https://forms.gle/Vxa8WYqKqtkrisND6 (add to `people.json` by hand, only with consent).

## 5. Content rules
- Award post, one per award: IAT banner (body top and `cover`); `## The award` (name, programme, award, event, place, dates, title, authors, * corresponding, 2-3 plain sentences); `## Congratulations`; `## Best wishes`; IAT link; 5-6 `highlights` with certificates; no `certificates` field. Models: `tsb-2026-bronze-medal.md`, `orchid-symposium-2026-young-best-poster.md`.
- Celebrations, participations: one-sentence caption, 5-10 highlights, full album in `sections`.
- Papers: `tools/paper-post-template.md`; progress in `tools/papers-todo.md`, `paper-audit-batch1.md`.
- Blog, protocols: plain language; never invent values.
- Never invent names, dates, affiliations or links. Do not identify people from faces.

## 6. Design decisions
- Logo link opens `/about/`; "Home" is in the menu.
- Keep the footer text and site editor credit.
- `structuralbiology.org` stays first in Useful Links.

## 7. Legal and accessibility (29 Dec 2026)
- YouTube and Google Calendar load on click (`clickToLoad` in `site.json`). New iframes use `data-embed`, not `src`.
- Privacy page and terms are drafts. Privacy notes sit beside the Google Forms.
- Every new content image needs alt text.
- No cookie banner or refund policy (no advertising cookies, nothing sold). Recheck if that changes.
- Undo: `git revert` the commit "Legal and accessibility upgrade".

## 8. Open items
- PI or university data officer: approve privacy and terms; set how long form answers are kept.
- Thai speaker: check `/th/` and the Thai privacy summary.
- Check photo rights (shop photo, tea spoons, T4 phage diagram) and health claims about the creams.
- Get consent for personal photos and quotes.
- Poster blog: check the Or 2015 link.
- Add names for CEO, moderator, editor, news manager, lab manager.
- Orchid post: affiliations missing; Bir to check the research description.
- TSB post: confirm co-author spellings.
- Many posts lack an exact `date:`.
- Check with the PI which "current" members have finished.

## 9. Lessons
- A passing build does not test page scripts. After editing one, check that pages do not freeze.
- Join a destructive command to the next with `&&`.
- `npm run dev` blocks the terminal; open a new one with `+`.
- Browser upload is limited to 100 files; use Codespaces.
