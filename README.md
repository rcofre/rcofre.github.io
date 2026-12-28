# rcofre.github.io

Personal website of Rodrigo Cofré, built with Jekyll on GitHub Pages.

## Add a paper

Create one file in `_publications/`, for example `2027-short-title.md`:

```yaml
---
title: "Title of the paper"
collection: publications
date: 2027-01-31
venue: "Journal 1(2), 3-4"
authors: ["First Author", "Rodrigo Cofré"]
doi: "10.xxxx/xxxxx"
paper: "https://doi.org/10.xxxx/xxxxx"
code: "https://github.com/..."        # optional
fulltext: "https://pmc.ncbi.nlm.nih.gov/articles/..."   # optional
preprint: "https://arxiv.org/abs/..." # optional
cover: thalamus                       # image in assets/v2/img/, without .jpg; needed for the paper to be listed
themes: [consciousness, models]       # keys in _data/themes.yml
featured: true                        # optional, shows it on the home page
---

Summary of the paper.
```

It then appears on the publications page, in its research lines, and under Latest.

## Other content

- Research lines: `_data/themes.yml`
- Talks: one file per talk in `_talks/`; add `watch:` with a link to list it under "Watch and listen"
- Videos on the Explore page: `_data/explore.yml`; live illusions: `assets/v2/demos.js`
- Collaborators: `_data/collaborators.yml`; `python3 tools/explore.py` redraws the co-author network
- First year listed on the publications page: `publications_since` in `_config.yml`
- Design: `_layouts/v2*.html`, `_includes/v2-*.html`, `assets/v2/`
- Illustrations: `tools/covers.py` draws the covers in `assets/v2/img/`

Figures marked "CC BY 4.0" are cropped from the cited papers. The cortical surface is fsaverage5 (FreeSurfer); its activity on this site is synthetic.
