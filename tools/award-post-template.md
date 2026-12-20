# Template: one news post per award (from the certificate picture)

Save as `src/content/news/<short-event-name>.md`. Put the certificate and photos in `public/img` first (same ids as the other photos).

```
---
title: "Event name, e.g. 5th SUT National Academic Conference (SUT-NAC)"
category: "awards"
date: 2026-09-04            # exact day on the certificate; or use  year: 2026
summary: "ONE sentence: who received which award, at which event, where and when."
cover: "<id of the best event photo, never the PI portrait>"
certificate: "<id of the certificate picture>"
highlights: ["id1", "id2", "id3", "id4", "id5", "id6"]   # the 5 to 10 best photos
sections: [{"title": "Album", "images": ["every", "photo", "id", "of", "the", "album"]}]
---
```

Rules: the text is the one-sentence `summary` only (leave the body empty). `highlights` = 5 to 10 photos. `sections` = the full album, which is shown on the Galleries page, linked from the post by "See the full album".

## Prompt for a Claude chat (upload the certificate picture and event photos)

> Read this certificate picture. Give me: award name, recipient, event, organiser, place and date exactly as printed (say if anything is hard to read). Then write ONE sentence summary and a news post file in the template format above. Choose the 5 to 10 best photos for `highlights` (variety: stage, group, poster, certificate; no blurry or duplicate shots). Do not invent names or dates.

## How to choose the 5 to 10 highlight photos
Pick in this order, one or two of each:
1. The certificate or award itself (and the award on stage, if there is a photo).
2. The lab member(s) who won, clearly visible, so the person can be named in the caption.
3. A photo that shows the event (banner, stage, poster board, venue).
4. Group photos: the lab team, or the team with the organisers.
Skip blurry, duplicate and crowd shots; keep the rest in the full album.
