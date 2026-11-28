---
description: "Image super-resolution for beginners: see what bicubic interpolation loses, run it in Python, and measure the result, then build up to CNNs, transformers, and diffusion models."
hide:
  - navigation
  - toc
---

<div class="bb-hero" markdown>

# Image super-resolution for beginners

See what gets lost when a photo shrinks, then enlarge it in Python and measure how close you get to the original.
From there, the course builds up to the methods behind modern upscalers: CNNs, transformers, and diffusion models.
{ .bb-lead }

[Start Lesson 1 <span aria-hidden="true">→</span>](00-start-here/01-problem-statement.md){ .md-button .md-button--primary }
[Browse lessons](#lessons){ .md-button }
{ .bb-actions }

Lesson 1 takes about 10 minutes and needs only a browser.
{ .bb-note }

</div>

<figure class="bb-gallery bb-gallery--two" style="--item: 240px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![Whiskers in a small copy of the photo, enlarged four times with bicubic interpolation: a smooth blur](assets/img/lessons/cat-whiskers-bicubic.png){ .no-lightbox width="240" height="240" }<span class="bb-gallery__label">Bicubic ×4</span></div>
<div class="bb-gallery__item" markdown="span">![The same whiskers in the original photo: fine white strands](assets/img/lessons/cat-whiskers-original.png){ .no-lightbox width="240" height="240" }<span class="bb-gallery__label">Original</span></div>
</div>
<figcaption>Look at the whiskers in the lower left. Which image still shows the fine strands?</figcaption>
</figure>

## Lessons

No machine-learning background needed: school-level math is enough.
{ .bb-note }

<!-- progress:lessons -->

## Where the course goes

After these lessons, the course continues in two stages. They are being written, and the course plan links each
chapter as soon as it is published.

<!-- Kept out of search, which should lead to written lessons rather than to this preview. -->
<div class="bb-outline" data-search-exclude="true" markdown>

- **Core course:** how images are formed and degraded, classical reconstruction, the deep-learning basics, and CNNs
  from SRCNN to EDSR and RCAN, with fair ways to compare them.
- **Advanced topics:** realistic textures with GANs, real-world photos, transformers such as SwinIR, diffusion models,
  enlargement to any scale, video, and deployment.

</div>

[See the full course plan](00-start-here/course-plan.md){ .md-button }
[Glossary](appendix/glossary.md)
[Reference](appendix/index.md)
{ .bb-actions }
