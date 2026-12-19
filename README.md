# MYLab@SUT website (Astro + Tailwind)

## Run locally
    npm install
    npm run dev        # http://localhost:4321

## Edit content (no code needed)
All text lives in `src/data/*.json`: people, news, projects, protocols.
Put photos in `public/people/`, PDFs in `public/protocols/`, and reference them like `/people/name.jpg`.
Replace `public/logo.svg` and `public/favicon.svg` with the real MYLab logo.

## Publications (automatic)
1. In the GitHub repo: Settings > Secrets and variables > Actions > Variables > New variable `ORCID` = `0000-0000-0000-0000`.
2. The site rebuilds every Monday and on each push, pulling papers from OpenAlex.
   To test locally: `ORCID=0000-0000-0000-0000 npm run publications`

## Deploy
1. Create a repo (e.g. `mylab-sut.github.io`), push this folder to `main`.
2. Settings > Pages > Source: **GitHub Actions**.
3. Edit `site` (and `base` if it is a project site) in `astro.config.mjs`.
4. Custom domain: Settings > Pages > Custom domain, then set `site` to it.

## Adding pictures (no code needed)
In GitHub: open the folder, click Add file > Upload files, drop the photos, Commit changes. The site rebuilds itself in about 2 minutes.

- **Gallery albums:** `src/assets/gallery/<album>/` (my-awards, trainings, workshops-seminars, meetings, refreshments, celebrations). Add albums in `src/data/albums.json`.
- **People photos:** `src/assets/people/` named after the person, lowercase with dashes, e.g. `montarop-yamabhai.jpg`.
- **News pictures:** `src/assets/news/`, then write the file name in the `image` field of `src/data/news.json`.
- **Inspirations:** `src/assets/inspirations/`, file name in `src/data/inspirations.json`.
Tip: resize photos to about 2000 pixels wide before uploading; the site makes smaller versions automatically.
