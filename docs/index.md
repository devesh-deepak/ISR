---
description: "A beginner-to-advanced guide to image super-resolution: from sampling theory and interpolation to CNNs, transformers, and diffusion models."
hide:
  - navigation
  - toc
---

<div class="bb-hero" markdown>
<div class="bb-hero__text" markdown>

<p class="bb-hero__kicker">Open study notes · beginner to advanced</p>

# Beyond Bicubic

<p class="bb-hero__lead">A complete guide to <strong>image super-resolution</strong>, from sampling theory and bicubic
interpolation through classical reconstruction, sparse coding, and CNNs to transformers and diffusion models.</p>

[Start with the problem :material-arrow-right:](00-start-here/01-problem-statement.md){ .md-button .md-button--primary }
[See the syllabus](00-start-here/syllabus.md){ .md-button }

</div>
<figure class="bb-hero__figure">
<svg viewBox="0 0 480 300" role="img" aria-labelledby="bb-hero-title bb-hero-desc" xmlns="http://www.w3.org/2000/svg">
<title id="bb-hero-title">One low-resolution pixel, many possible high-resolution patches</title>
<desc id="bb-hero-desc">Four different 4 by 4 patches (flat gray, a checkerboard, a diagonal edge, and a bright dot) all average to the same gray value, so each produces the same low-resolution pixel. Super-resolution must choose between them.</desc>
<defs><marker id="bb-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"/></marker></defs>
<rect x="10" y="10" width="240" height="282" rx="14" fill="none" stroke="currentColor" stroke-opacity=".2"/>
<g shape-rendering="crispEdges"><rect x="24" y="22" width="24" height="24" fill="#808080"/><rect x="48" y="22" width="24" height="24" fill="#808080"/><rect x="72" y="22" width="24" height="24" fill="#808080"/><rect x="96" y="22" width="24" height="24" fill="#808080"/><rect x="24" y="46" width="24" height="24" fill="#808080"/><rect x="48" y="46" width="24" height="24" fill="#808080"/><rect x="72" y="46" width="24" height="24" fill="#808080"/><rect x="96" y="46" width="24" height="24" fill="#808080"/><rect x="24" y="70" width="24" height="24" fill="#808080"/><rect x="48" y="70" width="24" height="24" fill="#808080"/><rect x="72" y="70" width="24" height="24" fill="#808080"/><rect x="96" y="70" width="24" height="24" fill="#808080"/><rect x="24" y="94" width="24" height="24" fill="#808080"/><rect x="48" y="94" width="24" height="24" fill="#808080"/><rect x="72" y="94" width="24" height="24" fill="#808080"/><rect x="96" y="94" width="24" height="24" fill="#808080"/></g><rect x="24" y="22" width="96" height="96" fill="none" stroke="currentColor" stroke-opacity=".45"/><text x="72" y="136" text-anchor="middle" class="bb-svg-label">flat</text><g shape-rendering="crispEdges"><rect x="140" y="22" width="24" height="24" fill="#ffffff"/><rect x="164" y="22" width="24" height="24" fill="#000000"/><rect x="188" y="22" width="24" height="24" fill="#ffffff"/><rect x="212" y="22" width="24" height="24" fill="#000000"/><rect x="140" y="46" width="24" height="24" fill="#000000"/><rect x="164" y="46" width="24" height="24" fill="#ffffff"/><rect x="188" y="46" width="24" height="24" fill="#000000"/><rect x="212" y="46" width="24" height="24" fill="#ffffff"/><rect x="140" y="70" width="24" height="24" fill="#ffffff"/><rect x="164" y="70" width="24" height="24" fill="#000000"/><rect x="188" y="70" width="24" height="24" fill="#ffffff"/><rect x="212" y="70" width="24" height="24" fill="#000000"/><rect x="140" y="94" width="24" height="24" fill="#000000"/><rect x="164" y="94" width="24" height="24" fill="#ffffff"/><rect x="188" y="94" width="24" height="24" fill="#000000"/><rect x="212" y="94" width="24" height="24" fill="#ffffff"/></g><rect x="140" y="22" width="96" height="96" fill="none" stroke="currentColor" stroke-opacity=".45"/><text x="188" y="136" text-anchor="middle" class="bb-svg-label">checkerboard</text><g shape-rendering="crispEdges"><rect x="24" y="160" width="24" height="24" fill="#808080"/><rect x="48" y="160" width="24" height="24" fill="#ffffff"/><rect x="72" y="160" width="24" height="24" fill="#ffffff"/><rect x="96" y="160" width="24" height="24" fill="#ffffff"/><rect x="24" y="184" width="24" height="24" fill="#000000"/><rect x="48" y="184" width="24" height="24" fill="#808080"/><rect x="72" y="184" width="24" height="24" fill="#ffffff"/><rect x="96" y="184" width="24" height="24" fill="#ffffff"/><rect x="24" y="208" width="24" height="24" fill="#000000"/><rect x="48" y="208" width="24" height="24" fill="#000000"/><rect x="72" y="208" width="24" height="24" fill="#808080"/><rect x="96" y="208" width="24" height="24" fill="#ffffff"/><rect x="24" y="232" width="24" height="24" fill="#000000"/><rect x="48" y="232" width="24" height="24" fill="#000000"/><rect x="72" y="232" width="24" height="24" fill="#000000"/><rect x="96" y="232" width="24" height="24" fill="#808080"/></g><rect x="24" y="160" width="96" height="96" fill="none" stroke="currentColor" stroke-opacity=".45"/><text x="72" y="274" text-anchor="middle" class="bb-svg-label">edge</text><g shape-rendering="crispEdges"><rect x="140" y="160" width="24" height="24" fill="#555555"/><rect x="164" y="160" width="24" height="24" fill="#555555"/><rect x="188" y="160" width="24" height="24" fill="#555555"/><rect x="212" y="160" width="24" height="24" fill="#555555"/><rect x="140" y="184" width="24" height="24" fill="#555555"/><rect x="164" y="184" width="24" height="24" fill="#ffffff"/><rect x="188" y="184" width="24" height="24" fill="#ffffff"/><rect x="212" y="184" width="24" height="24" fill="#555555"/><rect x="140" y="208" width="24" height="24" fill="#555555"/><rect x="164" y="208" width="24" height="24" fill="#ffffff"/><rect x="188" y="208" width="24" height="24" fill="#ffffff"/><rect x="212" y="208" width="24" height="24" fill="#555555"/><rect x="140" y="232" width="24" height="24" fill="#555555"/><rect x="164" y="232" width="24" height="24" fill="#555555"/><rect x="188" y="232" width="24" height="24" fill="#555555"/><rect x="212" y="232" width="24" height="24" fill="#555555"/></g><rect x="140" y="160" width="96" height="96" fill="none" stroke="currentColor" stroke-opacity=".45"/><text x="188" y="274" text-anchor="middle" class="bb-svg-label">dot</text>
<line x1="258" y1="150" x2="324" y2="150" stroke="currentColor" stroke-width="2" marker-end="url(#bb-arrow)"/>
<text x="291" y="140" text-anchor="middle" class="bb-svg-label">average</text>
<rect x="336" y="114" width="72" height="72" fill="#808080" stroke="currentColor" stroke-opacity=".6" shape-rendering="crispEdges"/>
<text x="372" y="208" text-anchor="middle" class="bb-svg-label bb-svg-strong">1 LR pixel</text>
<text x="372" y="226" text-anchor="middle" class="bb-svg-label">value 0.5</text>
<path d="M372,106 C372,58 330,46 262,46" fill="none" stroke="currentColor" stroke-width="2" stroke-dasharray="5 5" marker-end="url(#bb-arrow)"/>
<text x="370" y="32" text-anchor="middle" class="bb-svg-label bb-svg-strong">super-resolution:</text>
<text x="370" y="50" text-anchor="middle" class="bb-svg-label">which one?</text>
</svg>
<figcaption>Four different 4 × 4 patches, one identical low-resolution pixel. Every super-resolution method is a way of choosing.</figcaption>
</figure>
</div>

<div class="bb-progress-strip" markdown>

<!-- progress:summary -->

</div>

## Where does the new detail come from?

A small image cannot tell you what its missing pixels were. Every method in these notes is an answer to one question:
*if the detail isn't in the input, where does it come from?*

<div class="grid cards bb-cards" markdown>

-   :material-grid:{ .lg .middle } __Neighboring pixels__

    ---

    Interpolation spreads what the image already has. Fast and safe, but it adds no information.

    [:octicons-arrow-right-24: Chapter 5](02-classical/05-interpolation/index.md)

-   :material-camera-burst:{ .lg .middle } __Extra measurements__

    ---

    Several shifted photos sample the same scene at different points: real, new evidence.

    [:octicons-arrow-right-24: Chapters 7 and 52](02-classical/07-multiframe-reconstruction.md)

-   :material-function-variant:{ .lg .middle } __Assumptions__

    ---

    Natural images are mostly smooth with sparse edges; priors turn that into mathematics.

    [:octicons-arrow-right-24: Chapters 8–9](02-classical/09-priors-and-limits.md)

-   :material-texture-box:{ .lg .middle } __Examples__

    ---

    A training set, or the image itself, shows what detail usually accompanies a low-resolution patch.

    [:octicons-arrow-right-24: Chapters 10–21](02-classical/10-example-based/index.md)

-   :material-creation:{ .lg .middle } __Generative models__

    ---

    GANs and diffusion models sample plausible detail: realistic, but not necessarily true.

    [:octicons-arrow-right-24: Chapters 26 and 36–43](08-generative/38-diffusion-sr/index.md)

-   :material-compare-horizontal:{ .lg .middle } __A reference image__

    ---

    A related high-resolution photo lends its texture, if the correspondence holds.

    [:octicons-arrow-right-24: Chapter 45](09-specialized/45-reference-based.md)

</div>

## The learning path

Twelve parts, from a precise problem statement to the research frontier. Each part opens with the question it answers.

<div class="grid cards bb-cards" markdown>

-   :material-map-marker-path:{ .lg .middle } __Start here__

    ---

    What should a super-resolution system do?

    <small>Chapter 0 · 3 pages</small>

    [:octicons-arrow-right-24: Open](00-start-here/01-problem-statement.md)

-   :material-image-filter-center-focus:{ .lg .middle } __Part I · Image formation__

    ---

    What information does a low-resolution image retain?

    <small>Chapters 1–4 · 4 pages</small>

    [:octicons-arrow-right-24: Open](01-image-formation/index.md)

-   :material-grid:{ .lg .middle } __Part II · Classical methods__

    ---

    How did researchers use interpolation, multiple frames, priors, and patches?

    <small>Chapters 5–11 · 23 pages</small>

    [:octicons-arrow-right-24: Open](02-classical/index.md)

-   :material-brain:{ .lg .middle } __Part III · Deep learning foundations__

    ---

    How does a network learn to reconstruct a larger image?

    <small>Chapters 12–15 · 4 pages</small>

    [:octicons-arrow-right-24: Open](03-dl-foundations/index.md)

-   :material-layers-triple:{ .lg .middle } __Part IV · CNN architectures__

    ---

    Why did later CNNs use new upsampling and feature extraction designs?

    <small>Chapters 16–21 · 23 pages</small>

    [:octicons-arrow-right-24: Open](04-cnn-architectures/index.md)

-   :material-scale-balance:{ .lg .middle } __Part V · Data, metrics & evaluation__

    ---

    How do we compare methods fairly?

    <small>Chapters 22–24 · 3 pages</small>

    [:octicons-arrow-right-24: Open](05-evaluation/index.md)

-   :material-eye:{ .lg .middle } __Part VI · Perceptual & real-world SR__

    ---

    How do we handle natural-looking detail and unknown degradations?

    <small>Chapters 25–30 · 22 pages</small>

    [:octicons-arrow-right-24: Open](06-perceptual-real-world/index.md)

-   :material-dots-grid:{ .lg .middle } __Part VII · Transformers & beyond__

    ---

    What does attention contribute to reconstruction?

    <small>Chapters 31–35 · 13 pages</small>

    [:octicons-arrow-right-24: Open](07-transformers/index.md)

-   :material-creation:{ .lg .middle } __Part VIII · Generative SR__

    ---

    How do we sample plausible detail, and keep it faithful to the input?

    <small>Chapters 36–43 · 23 pages</small>

    [:octicons-arrow-right-24: Open](08-generative/index.md)

-   :material-magnify-plus:{ .lg .middle } __Part IX · Arbitrary scale & domains__

    ---

    What changes when the scale, the extra inputs, or the image domain change?

    <small>Chapters 44–51 · 12 pages</small>

    [:octicons-arrow-right-24: Open](09-specialized/index.md)

-   :material-camera-burst:{ .lg .middle } __Part X · Burst, video & deployment__

    ---

    What changes with several frames, time, or a hardware budget?

    <small>Chapters 52–55 · 10 pages</small>

    [:octicons-arrow-right-24: Open](10-video-deployment/index.md)

-   :material-school:{ .lg .middle } __Part XI · Synthesis__

    ---

    How do I put it all together, evaluate honestly, and keep learning?

    <small>Chapters 56–59 · 4 pages</small>

    [:octicons-arrow-right-24: Open](11-synthesis/index.md)

</div>

## How every page is built

<div class="bb-steps" markdown>

1. **Question.** One guiding question, the pages it builds on, and where its detail comes from.
2. **Idea.** The method in plain language, before any equation.
3. **Mechanics.** Inputs, outputs, assumptions, equations, and tensor shapes.
4. **Example and code.** A worked example and minimal code you can run.
5. **Lab.** A fixed experiment with expected observations, successes, and failures.
6. **Check and read.** A short self-test and one or two primary papers.

</div>

## Who this is for

Students, engineers, and researchers who know some Python and want the whole picture, not just the latest model.
No deep-learning background is assumed: [Part III](03-dl-foundations/index.md) teaches what you need. Start with
[how to use these notes](00-start-here/index.md), pick a [reading track](00-start-here/roadmap.md), and follow the
[study log](00-start-here/study-log.md) as pages are written.
