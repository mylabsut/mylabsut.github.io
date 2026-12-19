# Migration notes: what was moved, changed, and what needs your eyes

Generated from `combined_output.md` (37 Google Sites pages) on 19 Dec 2026.

## Photos
The export only contained links to Google-hosted pictures (618 distinct ones are used). Run `npm run images`
once to download them into `public/img/` (about 50 MB after shrinking). Until then pages build but pictures are blank.
Pictures have no alt text in the export; gallery photos are labelled by album, article figures are marked decorative.
Add descriptions in the Markdown (`![description](/img/xxxx.webp)`) where it matters.

## Please check
1. **Dates.** Google pages carry no dates. Years were taken from the Awards page where it showed them
   (5th SUT-NAC 2026, Gold Medal 2026, MY Winners 2026, Best Oral/Poster 2025) and from paper names.
   No year yet: `my-awards`, `congratulations-dr-sabita-prajapati`, `farewell-dr-sabita`, `happy-59th-birthday-ajarn`,
   `synbio-challenges-shenzhen` (add `year:` in each file's header).
2. **SynBio year conflict.** The Awards page lists the Shenzhen gold medal under 2026, but the SynBio text mentions
   "SynBio Challenges 2025 (August 6 to 10)". Both are published as written.
3. **Overlapping albums.** "Best Oral and Best Poster" and "MY Winners" share 44 of 53 photos. Prune one if unintended.
4. **Content that did not come through** (embedded files, videos and documents are not in the export):
   - Papers: "Listen to the authors" audio (Istomina 2025); the Min 2024, Aprilia 2026 and Cuoung 2026 pages were empty
     (Aprilia and Cuoung are not published).
   - SynBio: the "Summary" block and the YouTube video described in the text.
   - FBS protocol: the "General Info" section was empty; the Protocol step is a single image.
   - Collaboration: the "Partners" list; the Junjira S. Oliveira and Mary Brunkow sub-pages were empty.
   - Galleries: the Trainings, Workshops/Seminars, Meetings, Refreshments and Celebrations albums were not in the export.
   - The PI CV page (`contact/montarop/cv-of-pi`): replaced by a link to the research profile.
5. **Home video.** The YouTube ID (`Eeip6NLqI00`) came from the live Google page; confirm it is the right video.
6. **People** (`src/data/people.json`):
   - The social icons on every card except the PI's pointed to the PI's own accounts (template leftovers). They were dropped.
   - Nguyen Cao Cuong appeared in both Current and Alumni. Kept in Current only.
   - Thae Thae Min is under Alumni with "2021–present". Check.
   - As of today several "current" people have end years already passed (Polina 2021–2025; Shrijana, Biru, Chetana,
     Tanveer, Htet, Myo up to 2026). Move them to alumni if they have left.
   - "Merilies Welt" is spelled "Marilies" (as in her LinkedIn address).
   - Confirm everyone agrees to their photo, quote and contact details being public (Thai PDPA).
7. Email `montarop@sut.ac.th` and phone numbers are the ones already public on the Google Site.
8. Typos fixed in text: hapiness, labotaroy, Mynmar, Birtday, Buidling. Project "Selected papers" labels are as truncated on the original.
