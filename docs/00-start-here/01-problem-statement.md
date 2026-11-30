---
description: "Learn what downsampling does, see which details it removes, and explore how super-resolution estimates them."
status: done
needs: Browser only       # shown with the lesson on the home page
time: 10 min
hide:
  - footer
---

# What is image super-resolution?

Image super-resolution (SR) starts with a low-resolution (LR) image $y$ and estimates how the same scene would
look on a finer pixel grid. We denote the high-resolution (HR) original $x$ and its estimate $\hat{x}$, read “x hat.”
{ .bb-lead }

## What is downsampling?

*Downsampling* reduces the number of rows and columns in an image. The scale factor $s$ is the ratio of the HR
size to the LR size along each axis. At $s=4$, downsampling divides the width and height by four. We write this
as $y = x\downarrow_s$.

In these lessons, we downsample a known HR image $x$ to make a test input $y$. We keep $x$ as a reference so we
can compare the estimated image $\hat{x}$ with the original. In a real application, $y$ might already be a
low-resolution photo from a camera.

## What downsampling removes { #see-what-was-lost }

The photo below shows Chelsea the cat, a sample image from scikit-image. We use the 256 × 256 version as the HR
reference $x$ and downsample it to make the 64 × 64 input $y$ shown in the thumbnail. On the left, *bicubic
interpolation* upsamples $y$ to the original dimensions by estimating values from nearby input pixels. Look at
the whiskers below the nose in that estimate $\hat{x}$ and in the reference on the right.

<figure class="bb-compare" markdown="0">
  <div class="bb-compare__stage">
    <img class="no-lightbox" src="../../assets/img/lessons/cat-bicubic.png" alt="Bicubic ×4 output with faint whiskers and blurred fur" data-label="Bicubic ×4" width="256" height="256">
    <img class="no-lightbox" src="../../assets/img/lessons/cat-original.png" alt="The original 256 × 256 photo with distinct whiskers and fine fur texture" data-label="Original" width="256" height="256">
  </div>
  <figcaption>
    <img class="bb-compare__thumb no-lightbox" src="../../assets/img/lessons/cat-small.png" alt="The 64 × 64 input" width="64" height="64">
    <span>The thumbnail is the 64 × 64 LR input. The bicubic ×4 estimate is on the left and the 256 × 256 HR reference is on the right.</span>
  </figcaption>
</figure>

At $s=4$, the estimate $\hat{x}$ has $s^2=16$ times as many pixels as $y$. Downsampling mixed the bright whiskers
and dark fur in the same LR pixels, so the whiskers are faint in the upsampled image. A small example shows why
those mixed values leave the shape of the original detail uncertain.

## Why different HR patches can give the same LR pixel { #one-gray-pixel-two-different-originals }

Suppose we downsample by $s=2$ using *block averaging*. Each 2 × 2 HR patch $x$ becomes a single LR pixel $y$
with the mean of its four values. The two patches below use 8-bit grayscale, where 0 is black and 255 is white.

<figure class="bb-patches" markdown="0">
  <div class="bb-patches__row" role="img" aria-label="Patch A has four pixels of value 100. Patch B is a checkerboard of two pixels of value 0 and two of value 200. Each averages to one pixel of value 100.">
    <div class="bb-patch">
      <div class="bb-patch__grid">
        <span class="bb-patch__cell" style="background:#646464;color:#ffffff">100</span><span class="bb-patch__cell" style="background:#646464;color:#ffffff">100</span>
        <span class="bb-patch__cell" style="background:#646464;color:#ffffff">100</span><span class="bb-patch__cell" style="background:#646464;color:#ffffff">100</span>
      </div>
      <span class="bb-patch__name">Patch A</span>
    </div>
    <span class="bb-patches__arrow" aria-hidden="true">→</span>
    <div class="bb-patch">
      <div class="bb-patch__grid bb-patch__grid--one">
        <span class="bb-patch__cell" style="background:#646464;color:#ffffff">100</span>
      </div>
      <span class="bb-patch__name">One pixel</span>
    </div>
    <span class="bb-patches__arrow" aria-hidden="true">←</span>
    <div class="bb-patch">
      <div class="bb-patch__grid">
        <span class="bb-patch__cell" style="background:#000000;color:#ffffff">0</span><span class="bb-patch__cell" style="background:#c8c8c8;color:#111111">200</span>
        <span class="bb-patch__cell" style="background:#c8c8c8;color:#111111">200</span><span class="bb-patch__cell" style="background:#000000;color:#ffffff">0</span>
      </div>
      <span class="bb-patch__name">Patch B</span>
    </div>
  </div>
  <figcaption>Both patches average to 100. Patch A gives (100 + 100 + 100 + 100) / 4 and patch B gives (0 + 200 + 200 + 0) / 4.</figcaption>
</figure>

??? question "Can you tell which patch produced the LR value of 100?"
    Either patch could have produced it. A checkerboard with values of 80 and 120 also averages to 100 because
    the two increases of 20 balance the two decreases of 20.

If the four HR values are $a$, $b$, $c$, and $d$, the LR value is $y=(a+b+c+d)/4$. With $y=100$, all we know
from that pixel is that $a+b+c+d=400$. The sum can stay the same as the four values change. The rule that maps
$x$ to $y$ is the *degradation model*. Here it is block averaging. The cat example uses bicubic downsampling.

Estimating $x$ from $y$ is an *inverse problem*. It is *ill-posed* here because both HR patches produce the same
LR value. An estimate $\hat{x}$ is *data-consistent* if applying the same degradation model to it reproduces $y$.
Both patches meet that condition.

## How can we super-resolve an image? { #where-can-new-detail-come-from }

- **Interpolation** estimates values on a denser grid by copying or weighting nearby pixels in $y$. It gives us a
  *baseline*, a simple result to compare with more advanced methods.
- **Learning-based single-image super-resolution** uses a model trained on example images to estimate $\hat{x}$
  from one input $y$. What the model learns about likely details, such as strands of fur, acts as an *image prior*.
- **Multi-frame super-resolution** combines several LR images of the same scene. Slight shifts between frames
  sample the scene at different positions. Once the frames are aligned, those extra samples can help recover detail.

??? note "Further reading"
    - The [course notation](../appendix/notation.md) lists the symbols used in the lessons.
    - Wikipedia, [*Super-resolution imaging*](https://en.wikipedia.org/wiki/Super-resolution_imaging): a short overview,
      including optical techniques that this course does not cover.
    - **Moser et al.** (TPAMI 2023) — [*Hitchhiker's Guide to Super-Resolution: Introduction and Recent Advances*](https://arxiv.org/abs/2209.13131):
      a survey of modern methods, best read after the core course.

*Photo by Stefan van der Walt (CC0). [Chelsea the cat, scikit-image sample data](https://scikit-image.org/docs/stable/api/skimage.data.html#skimage.data.chelsea).*
{ .bb-prereq }

[**Next** Lesson 2 · One image, three upscaling methods](02-first-upscale.md){ .bb-next }
