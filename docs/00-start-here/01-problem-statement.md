---
description: "See how shrinking hides fine detail and why several originals can produce the same small image."
status: done
needs: Browser only       # shown with the lesson on the home page
time: 10 min
hide:
  - footer
---

# What is image super-resolution?

Image super-resolution estimates a high-resolution (HR) image from a low-resolution (LR) input. The goal is to
estimate fine detail on a denser pixel grid, even though several different originals can produce the same input.
{ .bb-lead }

## See what was lost

Look at the whiskers below the nose. On the left, a 64 × 64 photo has been enlarged to 256 × 256 using *bicubic
interpolation*, which estimates each output pixel using nearby input pixels. On the right is the original photo
before it was shrunk.

<figure class="bb-compare" markdown="0">
  <div class="bb-compare__stage">
    <img class="no-lightbox" src="../../assets/img/lessons/cat-bicubic.png" alt="The 64 × 64 input enlarged four times with bicubic interpolation: soft, with the whiskers gone" data-label="Bicubic ×4" width="256" height="256">
    <img class="no-lightbox" src="../../assets/img/lessons/cat-original.png" alt="The original 256 × 256 photo, with sharp whiskers and fur" data-label="Original" width="256" height="256">
  </div>
  <figcaption>
    <img class="bb-compare__thumb no-lightbox" src="../../assets/img/lessons/cat-small.png" alt="The 64 × 64 input" width="64" height="64">
    <span>Left: bicubic enlargement of this 64 × 64 input. Right: the 256 × 256 original.</span>
  </figcaption>
</figure>

The enlarged image has four times as many rows and columns, or 16 times as many pixels. Interpolation fills those
65,536 positions using the 4,096 pixels recorded in the small image. During shrinking, a thin whisker and the darker
fur beside it contributed to the same input pixels. Their brightness values were mixed together, and the precise
position of the whisker became hard to distinguish. In [Lesson 2](02-first-upscale.md) you will see how interpolation
fills the denser grid.

## One gray pixel, two different originals

Use a simple rule for shrinking. Replace each 2 × 2 block with one pixel equal to the average of its four values.
Here are two blocks of gray values, where 0 is black and 255 is white.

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
  <figcaption>Each arrow takes an average. Patch A: (100 + 100 + 100 + 100) / 4 = 100. Patch B: (0 + 200 + 200 + 0) / 4 = 100. Both give the same gray pixel.</figcaption>
</figure>

??? question "The small image has one pixel of value 100. Which block did it come from?"
    Either one. Both fit the evidence exactly. So does a checkerboard made with 80 and 120, because each increase
    above 100 is balanced by an equal decrease below it.

If the four unknown values are $a$, $b$, $c$, and $d$, the observed pixel tells us that $a + b + c + d = 400$.
That is one equation for four values. It fixes their sum while leaving room for different patterns. Pillow's bicubic
downsampling uses a wider, weighted combination of pixels, and it too can map different originals to the same input.

Going from the small image back to a possible original is an *inverse problem*. It is *ill-posed* here because there
is no unique answer. Shrinking an estimate and checking that it matches the input is called *data consistency*.
Both patches pass that check, even though one is flat gray and the other has a checkerboard.

## Where can new detail come from?

There are three ways to supply pixel values on the denser grid.

- **Interpolate within one image.** Use the input pixels as samples, or known values at positions on a grid.
  Estimate values between them by copying the closest sample or combining several neighbors. This works well when
  brightness changes gradually and tends to smooth thin features.
- **Combine several images of the same scene.** Two slightly shifted shots sample the scene at different positions.
  Once the shots are aligned, a sample from one shot can help fill a gap between samples from another.
- **Use patterns learned from other images.** A trained model can use patterns it has seen, such as strands in fur,
  to choose a plausible fine-scale pattern. This expectation about likely images is called a *prior*. Several choices
  can fit the same small image, so the model can draw a convincing strand in the wrong place.

**Next →** [Lesson 2 · Run your first upscale](02-first-upscale.md) and calculate one pixel by hand with three
interpolation methods.
{ .bb-next }

??? note "Further reading"
    - Wikipedia, [*Super-resolution imaging*](https://en.wikipedia.org/wiki/Super-resolution_imaging): a short overview,
      including optical techniques that this course does not cover.
    - **Moser et al.** (TPAMI 2023) — [*Hitchhiker's Guide to Super-Resolution: Introduction and Recent Advances*](https://arxiv.org/abs/2209.13131):
      a survey of modern methods, best read after the core course.

*Photo: "Chelsea the cat" by Stefan van der Walt, released under CC0, from the scikit-image sample images.*
{ .bb-prereq }
