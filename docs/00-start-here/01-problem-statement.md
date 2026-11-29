---
description: "See what downsampling removes and why different high-resolution images can produce the same input."
status: done
needs: Browser only       # shown with the lesson on the home page
time: 10 min
hide:
  - footer
---

# What is image super-resolution?

Image super-resolution (SR) estimates a high-resolution (HR) image from one or more low-resolution (LR) inputs.
When you have just one LR image, several different originals can explain the same observed pixels.
{ .bb-lead }

## What downsampling removes { #see-what-was-lost }

Look at the whiskers below the nose. The 64 × 64 input was made by *downsampling* the 256 × 256 original. On the
left, *bicubic interpolation* upsamples it back to the original dimensions by estimating each output value from
nearby input pixels.

<figure class="bb-compare" markdown="0">
  <div class="bb-compare__stage">
    <img class="no-lightbox" src="../../assets/img/lessons/cat-bicubic.png" alt="Bicubic ×4 output with faint whiskers and blurred fur" data-label="Bicubic ×4" width="256" height="256">
    <img class="no-lightbox" src="../../assets/img/lessons/cat-original.png" alt="The original 256 × 256 photo with distinct whiskers and fine fur texture" data-label="Original" width="256" height="256">
  </div>
  <figcaption>
    <img class="bb-compare__thumb no-lightbox" src="../../assets/img/lessons/cat-small.png" alt="The 64 × 64 input" width="64" height="64">
    <span>The bicubic output on the left uses the 64 × 64 input shown here. The 256 × 256 original is on the right.</span>
  </figcaption>
</figure>

The *scale factor* is 4 along each axis, so the output has $4^2 = 16$ times as many pixels as the input.
Downsampling combined values from the bright whiskers and dark fur into the same LR pixels. This makes the exact
positions of thin whiskers ambiguous.

## One gray pixel, two different originals

To downsample by a factor of two, replace each non-overlapping 2 × 2 block with its mean. The example uses 8-bit
grayscale values, with 0 for black and 255 for white.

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

If the four unknown values are $a$, $b$, $c$, and $d$, the observed mean implies $a + b + c + d = 400$. This
one equation fixes the sum and allows many different patterns. The rule that maps the HR image to the LR
observation is the *degradation model*. Here it is block averaging. The cat example uses bicubic downsampling.

Estimating the HR image from the LR observation is an *inverse problem*. In this example it is *ill-posed* because
the answer is ambiguous. An estimate is *data-consistent* if applying the same degradation model reproduces the
observed LR image. Both patches meet that condition.

## What can an SR method use? { #where-can-new-detail-come-from }

- **Interpolation** uses the LR pixels as samples, or known values on a grid. It estimates values between those
  samples by copying the closest one or combining nearby values.
- **Multi-frame super-resolution** uses several images of the same scene. Slight shifts give each frame samples
  at different positions. After aligning the frames, samples from one can fill gaps in another.
- **Learned super-resolution** uses patterns learned from training images. A learned *image prior* helps the model
  favor plausible details, such as fine strands in fur. A predicted strand can look natural even when the LR
  input leaves its exact position uncertain.

??? note "Further reading"
    - Wikipedia, [*Super-resolution imaging*](https://en.wikipedia.org/wiki/Super-resolution_imaging): a short overview,
      including optical techniques that this course does not cover.
    - **Moser et al.** (TPAMI 2023) — [*Hitchhiker's Guide to Super-Resolution: Introduction and Recent Advances*](https://arxiv.org/abs/2209.13131):
      a survey of modern methods, best read after the core course.

*Photo: "Chelsea the cat" by Stefan van der Walt, released under CC0, from the scikit-image sample images.*
{ .bb-prereq }

[**Next** Lesson 2 · Run your first upscale](02-first-upscale.md){ .bb-next }
