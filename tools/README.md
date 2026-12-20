# tools/ (not part of the website build)

- `banners/make.py`: draws the page banners. `python3 tools/banners/make.py` writes `out/*.svg`; copy them to `public/banners/`.
  Plain Python, no packages needed (for PNG previews: `pip install cairosvg`).
- `migration/`: the scripts that converted the Google Sites export into `src/content` and `src/data`.
  They need `combined_output.md` and have hard-coded paths (`/mnt/user-data/uploads`, `/home/claude/site`, `/tmp/data.json`)
  to edit before use. WARNING: running `gen.py` overwrites hand-edited content. Normally not needed again.
