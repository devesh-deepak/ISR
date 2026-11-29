# Outline review: v1 → v2

The original outline (`Image_Super_Resolution_Web_Notes_Outline.md`, left unchanged) became the syllabus of the site.
This file records what was kept, what changed, and why. The full revised outline is the **Full syllabus** page
(`docs/00-start-here/syllabus.md`).

## What v1 already did well (kept)

- It opens with a precise problem statement and the core ambiguity (flat patch versus checkerboard).
- The historical timeline is separate from the teaching order.
- One running question ties the guide together: *where does the proposed HR detail come from?*
- Every chapter has a lab with fixed inputs, plus a repeatable page design.
- Evaluation is a first-class topic (protocol, efficiency, perception versus distortion), and coverage runs up to 2026.

All v1 bullets were carried into the new pages, mostly word for word, as learning goals and labs.

## Problems found and how v2 fixes them

| Problem in v1 | Change in v2 |
| --- | --- |
| Chapters bundled 3–6 algorithms (e.g., ch. 14 VDSR + FSRCNN + ESPCN; ch. 28 six diffusion models), too much for one sitting | One page per algorithm or tight family: 37 chapters (0–36) → 60 chapters (0–59), 154 pages, about one page per study day |
| PSNR/SSIM first appeared in ch. 18, but labs compared methods numerically from ch. 5 | New ch. 6 *Measuring quality, part 1* right after interpolation; Part V keeps advanced metrics and protocol |
| Deep learning started at convolution, which is too fast for beginners | New ch. 12 *Neural networks in one chapter* |
| No setup step; the resize-implementation trap (a top cause of irreproducible numbers) appeared only in ch. 17 | Lesson 2 (install, run, pitfalls) and Reference → *Toolkit and reproducibility* |
| The MMSE / MAP / posterior-sampling distinction was implicit | Made explicit in ch. 4, together with the null space of the degradation operator; reused in ch. 25, 39, and 43 |
| No explanation of *why* the field moved from reconstruction to learning | New ch. 9 *Priors and the limits of reconstruction* (Baker & Kanade 2002; Lin & Shum 2004) |
| Diffusion basics were compressed into SR3 | New ch. 37 *Diffusion models from scratch* |
| Training-free diffusion solvers missing, though they connect Part I's inverse problem to diffusion | New ch. 39 (ILVR, DDRM, DDNM, DPS, GDP) |
| Generative priors before diffusion missing | New ch. 30 (PULSE, GLEAN, codebook priors, explorable SR) |
| Hallucination and trust only touched in passing | New ch. 43 *Hallucination and uncertainty* and ch. 57 *Trust and ethics* |
| Interpretability (LAM), which motivated HAT, missing | New 33.1 |
| Domain-specific SR packed into one chapter | Own chapters: faces, text, remote sensing, medical/scientific, other modalities, task-driven (45–51) |
| Industry upscaling (games, streaming, phones) absent | New ch. 54 and 52.1 (handheld multi-frame SR) |
| Pixel coordinate conventions, BI/BD/DN benchmark degradations, and the camera ISP absent | Added to ch. 1 and 3 |
| MambaIR filed under "other backbones" | Moved to Part VII as ch. 35, next to the transformers it competes with |
| SRFlow filed under "other backbones" | Opens Part VIII as ch. 36: the move from one answer to a distribution |
| Arbitrary-scale SR and RefSR sat inside the diffusion part | New Part IX (they are not diffusion-specific) |
| Part IX mixed burst, video, deployment, and capstone | Split into Part X (burst, video, real time, deployment) and Part XI (capstone, ethics, open problems, reading papers) |
| One link was dead: Freeman et al. 2002 PDF on `vision.csee.wvu.edu` | Replaced with DOI 10.1109/38.988747 |

## Methods added

Classical: NEDI and directional interpolation, Lanczos and B-splines, POCS, Huber-MRF and TV priors, nonlocal-means
SR, kernel regression, gradient-profile prior, neighbor embedding, Zeyde, kernel ridge regression, A+, SR forests,
RAISR, local self-examples, transformed self-exemplars.

CNN era: DRCN, DRRN, MemNet, SRDenseNet, SAN, HAN, CSNLN, NLSN, SRFBN, IDN, RFDN, RLFN, ECBSR, SAFMN, SPAN.

Perceptual and real-world: perceptual loss (Johnson), EnhanceNet, SFTGAN, RankSRGAN, SPSR, LDL, SRMD, IKC, DAN, DASR,
MANet, DCLS, MZSR, RealSR (kernel and noise injection), unpaired methods (Bulat et al., CinCGAN, frequency
separation), DPSR, DPIR, USRNet, real-pair capture (SR-RAW, DRealSR).

Transformers and backbones: Swin2SR, ESRT, ELAN, Omni-SR, CAT, DAT, ART, SRFormer, GRL, DRCT, ATD.

Generative: HCFlow, SRDiff, cascaded diffusion, DiffBIR, PASD, SeeSR, SUPIR, CCSR, DreamClear, AddSR, S3Diff, InvSR,
PiSA-SR, DiT4SR, Hallucination Score.

Arbitrary scale and reference: ArbSR, LTE, CiaoSR, SRNO, LINF, CLIT, IDM, Gaussian-splatting SR (GaussianSR, GSASR),
CrossNet, SRNTT, TTSR, MASA-SR, C2-Matching, DATSR.

Burst and video: HDR+, handheld multi-frame SR, deep reparametrization, BIPNet, Burstormer, VESPCN, TOFlow, TDAN,
EDVR, FRVSR, RBPN, BasicVSR, VRT, RVRT, TecoGAN, RealBasicVSR, Upscale-A-Video, MGLD-VSR, STAR, SeedVR, SeedVR2.

## Where each v1 chapter went

| v1 | v2 |
| --- | --- |
| 0 Problem statement | Lessons 1–3 (written) and Lesson 4 (planned); history and toolkit moved to Reference |
| 1–4 Image formation | 1–4 (same order, extended) |
| 5 Interpolation | 5 (5.1–5.4), then new 6 (PSNR and SSIM) |
| 6 Multi-frame reconstruction | 7 |
| 7 Spatial-domain reconstruction and priors | 8 (8.1–8.5) and 9 |
| 8 Example-based SISR | 10 (10.1–10.3) |
| 9 Sparse coding and local regression | 11 (11.1–11.4) |
| 10 CNN concepts | 13, after new 12 (neural networks) |
| 11 Train and validate | 14 |
| 12 Where upsampling happens | 16, right after SRCNN |
| 13 SRCNN | 15 |
| 14 Deeper and faster CNNs | 17 (17.1–17.4) |
| 15 Residual, dense, channel attention | 18 (18.1–18.3) and 19 (19.1–19.3) |
| 16 Progressive, feedback, lightweight | 20 (20.1–20.3) and 21 (21.1–21.4) |
| 17 Datasets | 22 |
| 18 Metrics | 6 (basics) and 23 |
| 19 Protocol | 24 |
| 20 Perceptual quality | 25 and 26 (26.1–26.4) |
| 21 Blind SR | 27 (27.1–27.4) |
| 22 Real degradations | 28 (28.1–28.3) |
| 23 Other formulations | 29 (29.1–29.3); new 30 (generative priors) |
| 24 Attention | 31 |
| 25 IPT to SwinIR | 32 (32.1–32.2) |
| 26 HAT, hybrids, efficient | 33 (33.1–33.2) and 34 (34.1–34.4) |
| 27 SR3 | 37 (diffusion basics) and 38 (38.1–38.2) |
| 28 Pretrained priors, fast and controllable diffusion | 40, 41, and 42 (ODTSR is 42.2) |
| 29 Continuous and arbitrary-scale | 44 (44.1–44.4) |
| 30 Other backbones and output distributions | 35 (Mamba), 36 (SRFlow), 42 (generative controls) |
| 31 Reference, domain, task-aware | 45–51 |
| 32 Burst | 52 (52.1–52.2) |
| 33 Video | 53 (53.1–53.4) |
| 34 Deployment | 55, after new 54 (real-time upscaling) |
| 35 Capstone | 56 |
| 36 Open questions and reading papers | 58 and 59, after new 57 (trust and ethics) |
| Historical timeline | Reference → *A short history* |
| Repeatable page design | `templates/page-template.md` and Author tools → *Style guide* |
| Appendices | Reference: history, notation, glossary, math, toolkit, atlas, recipes, troubleshooting, solutions, reading list, resources |
| Practical reading path | The beginner lessons on the home page; five reading tracks in Author tools → *Roadmap* |

## Reference checks

All 267 references were checked when v2 was written. arXiv IDs were confirmed against the arXiv API, DOIs against
Crossref, and every other URL with an HTTP request. Titles and first authors in the reading lists come straight from
arXiv metadata. Venues for 2024–2026 papers were confirmed on CVF Open Access or in the arXiv metadata; a few recent
preprints whose venue could not be confirmed are labelled "arXiv" with their year.

## Revision after the site reviews (v2.1)

A review of the live site found it cluttered for beginners: it published a 151-page plan before any lesson existed.
Changes made in response:

| Finding | Change |
| --- | --- |
| Unwritten pages filled the navigation, search, and home page | Only `status: done` pages are published (`hooks/publishing.py`). Planned and draft pages appear only in `mkdocs serve`; links to them become grey text |
| No lesson actually taught anything | Lessons 1–3 written and tested: see what bicubic loses, run it in Pillow, measure it with PSNR (scripts verified to print exactly what the lessons show) |
| Home page had about 25 click targets, a 0% progress bar, and a dense diagram | One heading, one button, a labeled small → bicubic → original comparison, the lesson list, and three prerequisites |
| Author tools in the learner menu | Progress, study log, syllabus, roadmap, and style guide moved to `docs/author/`, which is never published |
| Five blocks of chrome above every lesson | Title, one-sentence answer, one prerequisite line. Learning goals became author-only plan boxes; papers moved to a collapsed "Further reading" |
| Author imperatives ("Opening visual…", "Still to write") on live pages | Plan boxes are stripped from the published site; history, notation, and glossary finished |
| `TV dramas` rendered as "Total variation"; dotted underlines everywhere, no tooltips on touch screens | Global abbreviation list removed; terms are defined in the text and in the glossary |
| Three columns pinched lesson text; tablets lost the navigation | Page contents moved into the left navigation; one centered reading column of about 75 characters; no top tabs or breadcrumbs |
| Mismatched small font sizes; tiny tables | Two sizes only: body 0.82rem and secondary 0.75rem (tables, callouts, captions) |
| Comparison slider undiscoverable on touch and blank without JavaScript | Visible handle, labels, pointer dragging, arrow keys; without JavaScript both images show side by side |
| "First learned model" track out of order | SRCNN renumbered to chapter 15 and "Where and how to upsample" to 16, so the track runs 12 → 13 → 14 → 15 → 16 → 17.4 → 18.2 → 24 |
| Search for "upscale" surfaced the syllabus | Syllabus is author-only; "upscale" now finds Lesson 2 |

Not adopted: one finding said `anchor_linenums` adds line numbers to every code block. It only affects blocks that
already have line numbers, and none do; the unused setting was removed anyway. Where two findings disagreed on
the track order, the pedagogical argument won: SRCNN enlarges with bicubic first, so PixelShuffle is taught after it.

## Second revision after the site reviews (v2.2)

A second pair of reviews measured the lessons on phones, tablets, and laptops. Changes made in response:

| Finding | Change |
| --- | --- |
| Unclear whether the site needs a home page | A compact course index: title, one-line lead, a matching bicubic / original crop, the lessons as a numbered list (Lesson 1 marked "Start here"), what you need, and links to the course plan, glossary, and reference. No sidebar on the home page |
| Text column too narrow for figures on laptops, but too wide on tablets | Text and tables keep about 74 characters per line at every width. Figures use a 40rem column. Code lines up with the text and widens, centered, only for long lines |
| Three-image galleries shrank 256-pixel images to 109–176 pixels | Galleries show matching crops at an exact multiple of their size, with sharp pixels and links to the full images. On phones, a gallery of three becomes a row you swipe |
| The comparison slider enlarged its images in the browser | Sharp pixels at 2× (512 pixels at most). The 64 × 64 input sits in the caption. The drag hint appears only when the slider works |
| First action far down the page on phones | Two-sentence leads in the body color, tighter title spacing, and a cue above each figure. Lesson 3's lead previews the two scores it reproduces |
| Diagram labels too small on phones | The pixel-averaging diagram is HTML with real text, described for screen readers |
| Lessons repeated their next step; Lesson 3 ended on an unpublished lesson | One Next block per lesson and no theme footer. Lesson 3 ends with a task to try (score the cat's eye), a hidden answer, and the course plan |
| Unpublished titles looked like broken links and filled search results | Grey text, with "(coming soon)" in running prose. The course plan shows the next three pages; unpublished titles are kept out of search |
| Lesson 3's optional experiment was hard to follow | Marked optional; full images with the scored region boxed, then the scored centers at 4× with their scores |
| Glossary entries pointed to lessons by number only | References to published lessons link to the section that explains the term |
| Wording and code: averaging in Lesson 1, `pip` in Lesson 2, aligned images and identical images in Lesson 3 | Corrected. Scripts live in `docs/assets/code/`, are included in the pages, are offered as downloads, and fit a 360-pixel phone without scrolling. Each was run to confirm the printed output |
| Links that relied on color, low-contrast code colors, an unnamed progress bar, scrolling regions out of keyboard reach | Underlined links, new code colors, no progress bar, focusable scrolling regions. axe-core reports no violations on any published page in light or dark mode |
| 267 papers in one list | The reading list is grouped by topic, with a jump line and a "Good first reads" section |
| The template did not match the lessons | Template and style guide updated: two-sentence lead, optional "Before this", included code, galleries, one Next block |

The site also has a new look, at the author's request: white or near-black pages, thin rules, one terracotta
accent, quiet callouts, and open fonts (Newsreader for titles, Hanken Grotesk for text, JetBrains Mono for code).

Not adopted:

- **Turning off `navigation.sections`.** The concern was that every part would expand as the course grows. Parts stay
  collapsed until you open one (`navigation.expand` is off), and `navigation.prune` keeps each page's menu small.
- **Body text at 0.85rem.** The other review measured 0.82rem as comfortable on phones, so the size stays; the line
  height (1.7 → 1.65) and the measure changed instead.
- **Making Lesson 1 the home page.** A short index serves new and returning readers alike, and it grows with the
  course without moving Lesson 1 again.
- **Keeping the previous text font.** One review asked to keep it; the new design replaced it.

## Home page revision (v2.3)

Two reviews of the new home page found it calm but without a way in: no button was visible without scrolling, and the
introduction sounded like a short resizing tutorial rather than a course. Changes made in response:

| Finding | Change |
| --- | --- |
| No action on the first screen; the first lesson link sat 760–860 pixels down | A "Start Lesson 1" button and a "Browse lessons" button under the introduction, with "Lesson 1 takes about 10 minutes and needs only a browser." Both are visible without scrolling on a 320-pixel phone and a 1366 × 768 laptop |
| The introduction undersold the course | Two sentences: what the first lessons do, then where the course goes (CNNs, transformers, and diffusion models) |
| The whisker crops were small, and their caption explained instead of asking | Crops at 240 pixels (3×, sharp), with one question: "Look at the whiskers in the lower left. Which image still shows the fine strands?" |
| Nothing showed what each lesson needs or how long it takes | Each lesson in the list shows both, for example "Python and Pillow · 15 min", from the new front matter fields `needs:` and `time:` |
| No sign of what comes after Lesson 3 | A short "Where the course goes" section: the core course and the advanced topics, and a button to the full course plan |
| The lesson number 1 (white on terracotta, 3.1:1) and the "Start here" badge (4.0:1) failed contrast | The number is ink on terracotta (5.9:1). The badge is gone, since the button now marks where to start. Accent text is darker (`#a5492b`, 5.9:1 on white) |
| The title wrapped to three lines on phones | Title at 2.4em on larger screens and 2em on phones: two lines from 390 pixels up |

Not adopted:

- **A "Jump to Python" button to Lesson 2.** "Browse lessons" jumps to the list instead. It also serves returning
  readers, and the list shows what each lesson needs, so readers who want code pick Lesson 2 there.
- **The comparison slider on the home page.** It opens Lesson 1, one click away; showing it twice in a row repeats
  the same moment. The home page keeps the larger crops.
- **A new title.** "Image super-resolution for beginners" names the audience; the introduction now promises the rest.
- **A starter zip of lesson files.** Lessons 2 and 3 use two images each, downloaded where they are needed. A zip is
  worth adding when later lessons bring model weights and more files.

## Logo revision (v2.4)

Two reviews of the logo found that the pixel idea did not survive at real sizes: in the 24-pixel header and the
16-pixel browser tab, the small steps disappeared and the mark read as a rounded "D".

| Finding | Change |
| --- | --- |
| The pixel steps were too small to see (2–3 pixels at actual size) | The left half is drawn with larger pixels: steps 6 units deep on the 32-unit grid instead of 4, on a mark that fills more of the icon (4.5 pixels in the header instead of 3) |
| Nothing separated the pixelated half from the smooth half | A narrow vertical gap between the two halves, so the mark reads as before and after |
| 35 pixels between the mark and the site name | About 12 pixels, so they read as one unit. The logo link keeps its full clickable area |

The header logo and the favicon are the same single-color shape in `#d97757`. Candidates were compared at 16, 24,
and 48 pixels on white, light grey, and charcoal before choosing.

Not adopted:

- **Separated pixel squares in two tones.** At 16 pixels the squares merged into texture, and the lighter tone
  nearly vanished on white. One bold silhouette stays readable and also works in black and white.
- **A dark tile behind the favicon.** It shrank the mark and almost disappeared on dark browser tabs. The bare mark
  stayed clearly visible on light tabs in the same test.
- **The logo in the phone and tablet header.** The site name already identifies the site there, and the space is
  needed for long lesson titles. The logo still appears in the navigation drawer and the browser tab.

The note under the home page buttons ("Lesson 1 takes about 10 minutes…") was removed; the lesson list shows what
each lesson needs and how long it takes.

## Logo redesign (v2.5)

The split half-circle was legible but plain. The new mark is a circle whose top-left quarter is still pixels: the
exact pixel version of that quarter at 4 units per pixel, set apart from the smooth three quarters by a thin gap. One
shape tells the course's story, low resolution becoming high resolution, and the pixel quarter sits where an image
starts, at the top left. Seven concepts were compared at 16, 24, 48, and 96 pixels, beside the wordmark, in both
themes, and on browser tabs. The logo and the favicon stay one color, `#d97757`.

Not adopted: a two-tone version with deeper-colored pixels. It read as a highlighted pie-chart slice and turned
muddy on the dark theme.
