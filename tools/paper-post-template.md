# Template: one news post per paper

Save as `src/content/news/<firstauthor>-<year>-<journal>.md` (category `papers`).

```
---
title: "Surname et al., 2025, Journal"
category: "papers"
year: 2025
summary: "ONE sentence: the main idea in plain words."
links: [{"label": "Read the paper (doi:...)", "url": "https://doi.org/..."}]
paper: {"firstAuthor": "Name (lab, university, country)", "correspondingAuthor": "Name (lab, university, country)", "collaboration": ["MYLab, Suranaree University of Technology: Thailand", "Other lab, university: Country"], "journal": "Journal volume, pages (year)", "doi": "10.xxxx/xxxx", "authors": "Full author list", "graphicalAbstract": "image-id", "keyPoints": ["3 to 5 short findings"]}
---

## In brief

2 to 3 short paragraphs in plain language: the problem, what the team did, what they found. Write in your own words (do not paste the publisher's abstract).
```

## Prompt for a Claude chat
> Look up this paper (title + DOI). Give me: first author and affiliation, corresponding author (from the paper, not a database), every collaborating institution with its country, and the main idea. Then write the post file in the template above. Do not invent affiliations; mark anything unconfirmed "to be confirmed".
