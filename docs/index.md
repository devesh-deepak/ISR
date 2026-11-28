---
description: "Image super-resolution for beginners: enlarge a small image, compare it with the original, and see which details were lost. Then go further, one lesson at a time."
hide:
  - toc
---

<div class="bb-hero" markdown>

# Image super-resolution for beginners

Start with one small image. Enlarge it with bicubic interpolation, compare the result with the original, and see which
details were lost. The first exercise uses Python and Pillow.
{ .bb-hero__lead }

[Start Lesson 1 :material-arrow-right:](00-start-here/01-problem-statement.md){ .md-button .md-button--primary }

</div>

<figure class="bb-triptych" markdown>
<div class="bb-triptych__item bb-triptych__item--small" markdown="span">![The small 64 × 64 input](assets/img/lessons/cat-small.png){ .no-lightbox width="64" height="64" }<span class="bb-triptych__label">Small input<br>64 × 64</span></div>
<div class="bb-triptych__item" markdown="span">![The input enlarged four times with bicubic interpolation](assets/img/lessons/cat-bicubic.png){ .no-lightbox width="256" height="256" }<span class="bb-triptych__label">Bicubic ×4<br>256 × 256</span></div>
<div class="bb-triptych__item" markdown="span">![The original 256 × 256 photo](assets/img/lessons/cat-original.png){ .no-lightbox width="256" height="256" }<span class="bb-triptych__label">Original<br>256 × 256</span></div>
<figcaption>Bicubic enlargement restores the size, not the detail: the whiskers and fine fur are gone.</figcaption>
</figure>

## Start here

<!-- progress:lessons -->

## What you need

- Python 3 and a terminal. The lessons install Pillow and NumPy.
- School-level math: averages, squares, and logarithms.
- No machine-learning background. Neural networks are introduced from scratch later in the course.

## After the first lessons

The core course covers how images are formed, the classical methods, the first neural networks for super-resolution,
and how to evaluate them fairly. Advanced topics cover realistic textures, transformers, and diffusion models. New
lessons appear as they are written; the [course plan](00-start-here/course-plan.md) shows the whole route.
