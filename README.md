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
