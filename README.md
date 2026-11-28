# Beyond Bicubic

**A beginner-to-advanced guide to image super-resolution**: from sampling theory and bicubic interpolation, through
classical reconstruction, sparse coding, and CNNs, to transformers and diffusion models.

**Read it online:** https://devesh-deepak.github.io/ISR/

12 parts · 60 chapters · 151 pages · 267 cited papers. The notes are written one page a day; planned pages already
show their learning goals and primary readings, and the site's **Progress** page shows what is finished.

## Preview locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve            # open http://127.0.0.1:8000 — the page reloads when you save a file
```

## Publishing

GitHub Actions builds and publishes the site on every push to `main` (`.github/workflows/deploy.yml`).
One-time setup on GitHub:

1. Open **Settings → Pages → Build and deployment** and set **Source** to **GitHub Actions**.
2. Open the **Actions** tab and re-run the latest "Deploy site" run if it failed before step 1.

The site appears at https://devesh-deepak.github.io/ISR/ about a minute later. The workflow fills in the site URL,
repository link, and "edit this page" button automatically, so `mkdocs.yml` needs no username.

To work from another computer: `git clone git@github.com:devesh-deepak/ISR.git`.

## Daily writing workflow

1. Open the **Progress** page. "Next up" names the next unfinished page.
2. In that page's front matter, change `status: planned` to `status: draft`.
3. At the bottom of the file, a hidden `WRITING SCAFFOLD` comment holds the standard sections. Move the ones you need
   above it and write.
4. When the page is finished, set `status: done` and add an entry to `docs/00-start-here/study-log.md`.
5. Commit and push: `git add -A && git commit -m "Notes: 5.2 Bicubic" && git push`.

The progress bar, "Next up" link, part pages, and navigation icons update automatically from the `status:` field.

## Layout

```text
docs/
  index.md                      title page
  00-start-here/                how to use, chapter 0, roadmap, syllabus, progress, study log
  01-image-formation/ … 11-synthesis/   one folder per part; chapters with several methods are sub-folders
  appendix/                     math, notation, glossary, atlas, reading list, resources, style guide
  assets/                       logo, favicon, images (put figures in assets/img/<chapter>/)
  stylesheets/ javascripts/     theme additions, MathJax, the before/after slider
hooks/progress.py               reads `status:` from every page and builds the progress views
includes/abbreviations.md       terms that get a hover definition on every page
templates/page-template.md      blank page with every standard section
mkdocs.yml                      site configuration and navigation
.github/workflows/deploy.yml    builds with `mkdocs build --strict` and publishes to GitHub Pages
```

## Adding a page

Copy `templates/page-template.md` into the right folder under `docs/`, then add one line for it under `nav:` in
`mkdocs.yml`. The **Style guide** page on the site shows every component (callouts, math, code, tabs, diagrams,
figures, before/after comparisons, footnotes) with copy-ready source.

## Good to know

- The deploy runs `mkdocs build --strict`, so a broken internal link stops the deploy. Run `mkdocs build --strict`
  locally before pushing if you've moved pages around.
- `requirements.txt` pins MkDocs below 2.0. MkDocs 2.x is an incompatible rewrite.
- Material for MkDocs reaches end of life on 5 May 2027; it keeps receiving security fixes until then, and a built site
  keeps working afterwards. Its successor, Zensical, reads the same `mkdocs.yml`; only `hooks/progress.py` would need
  porting.
- `OUTLINE_REVIEW.md` explains how this outline differs from the original draft
  (`Image_Super_Resolution_Web_Notes_Outline.md`).
