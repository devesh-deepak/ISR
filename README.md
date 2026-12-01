# Beyond Bicubic

**Image super-resolution for beginners, and beyond.** Start by enlarging one small image and measuring what was lost,
then follow the course from classical methods to CNNs, transformers, and diffusion models.

**Read it online:** https://devesh-deepak.github.io/ISR/

The course has 12 parts, 60 chapters, and 4 beginner lessons. It is written one page at a time, and only finished
pages are published.

## How publishing works

Every page carries a status in its front matter:

| Front matter | Meaning | On the published site? |
| --- | --- | --- |
| `status: planned` | Outline and plan only | No |
| `status: draft` | Being written | No |
| `status: done` | Finished | Yes |
| no `status` | Home page, course plan, reference lists | Yes (landing pages once something below them is published) |

Pages in `docs/author/` (progress, study log, full syllabus, roadmap, style guide) are never published.

`hooks/publishing.py` applies these rules on every build. It removes unpublished pages from the navigation and search,
turns links to them into grey text, and strips the `!!! plan` author boxes. You never edit the navigation to publish a
page: change its status to `done` and push.

## Author view

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve            # http://127.0.0.1:8000: every page, with plans, status notes, and progress
```

`mkdocs serve` shows everything, including planned and draft pages, the plan boxes, and the **Author tools** section
(Progress, Study log, Full syllabus, Roadmap, Style guide). To check exactly what readers will get, run
`mkdocs build --strict` and open `site/index.html`, or wait for the deploy.

## Daily writing workflow

1. Open **Author tools → Progress** in `mkdocs serve`. "Next up" names the next unfinished page.
2. Set `status: draft` in that page's front matter. Its plan box lists what to cover.
3. Write it with the structure in `templates/page-template.md`: the plain answer first, then an example to look at,
   something to try, a quick check, and the next step. The **Style guide** shows every component with copy-ready source.
   Introduce each method with a worked example, as described in the [style guide](docs/author/style-guide.md#explain-every-method-intuitively).
   Put lesson scripts in `docs/assets/code/` and include them in the page, so the page and the download always match.
4. When it reads well on a phone, set `status: done` and add an entry to the study log.
5. Commit and push: `git add -A && git commit -m "Lesson: 5.1 Nearest & bilinear" && git push`.

GitHub Actions builds with `mkdocs build --strict` and publishes in about a minute. A broken link fails the build, so run
`mkdocs build --strict` locally first if you moved pages around.

## Layout

```text
docs/
  index.md                       home page
  00-start-here/                 beginner lessons and the public course plan
  01-image-formation/ … 11-synthesis/   one folder per part; chapters with several methods are sub-folders
  appendix/                      reference: history, notation, glossary, reading list, resources
  author/                        author tools (never published)
  assets/img/                    images; lesson files readers download live in assets/img/lessons/, Part I figures
                                 in assets/img/image-formation/
  assets/code/                   lesson scripts, included in pages and offered as downloads
  stylesheets/extra.css          the site's look: palette, fonts, layout, lesson components
  javascripts/extra.js           comparison slider and keyboard access to scrolling regions
  assets/diagrams/               SVG diagrams that lessons include inline, drawn by tools/
  assets/notebooks/              Colab notebooks for the lessons (Colab opens them from GitHub)
hooks/publishing.py              publishing rules and progress views
tools/interpolation_diagrams.py  draws the Lesson 2 interpolation diagrams; rerun it after changing the example
tools/*_figures.py               draw the figures of the Part I chapters, one script per chapter, with the same helpers
templates/page-template.md       blank lesson
mkdocs.yml                       site configuration and the full navigation
.github/workflows/deploy.yml     build and publish to GitHub Pages
```

## Adding a page

Copy `templates/page-template.md` into the right folder under `docs/`, then add one line for it under `nav:` in
`mkdocs.yml`. It stays private until its status is `done`. A Start-here lesson also sets `needs:` and `time:` in its
front matter (for example `needs: Python and Pillow` and `time: 15 min`); the home page shows them under the lesson.

## Good to know

- `requirements.txt` pins MkDocs below 2.0, because MkDocs 2.x is an incompatible rewrite.
- Material for MkDocs reaches end of life on 5 May 2027 and receives security fixes until then; a built site keeps
  working afterwards. Its successor, Zensical, reads the same `mkdocs.yml`; only `hooks/publishing.py` would need porting.
- The fonts are open-source and load from Google Fonts: Newsreader for titles, Hanken Grotesk for text, and
  JetBrains Mono for code.
- The lesson photo is "Chelsea the cat" by Stefan van der Walt (CC0), from the scikit-image sample images.
- `OUTLINE_REVIEW.md` records how the outline evolved from the original draft
  (`Image_Super_Resolution_Web_Notes_Outline.md`).
