---
description: "See what a small image loses when it is enlarged, and why several originals can produce the same small image."
status: done
needs: Browser only       # shown with the lesson on the home page
time: 10 min
hide:
  - footer
---

# What is image super-resolution?

Super-resolution estimates a larger, sharper image from a smaller one. Several originals can produce the same small
image, so the exact detail can be ambiguous.
{ .bb-lead }

## See what was lost

Look at the whiskers below the nose. On the left, a 64 × 64 photo has been enlarged four times with *bicubic
interpolation*, the standard way to resize an image. On the right is the original it was made from.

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

In the original, the whiskers and the striped fur are sharp. In the enlargement they are smooth or gone: bicubic
interpolation restored the size of the image, but not its detail. In [Lesson 2](02-first-upscale.md) you will make
this enlargement yourself.

## One gray pixel, two different originals

For this example, shrink each 2 × 2 block of pixels by taking its average. Here are two blocks of gray values, where 0
is black and 255 is white:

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
    Either one. Both fit the evidence exactly, and so do countless other blocks whose four values average to 100.
    The small image keeps the average and loses everything else, so any method that enlarges it has to choose what to
    put back.

Real resizing, such as Pillow's bicubic, uses a weighted average over more pixels, but the problem is the same: many
different large images shrink to the same small one. That is why super-resolution is called *ill-posed*. A method can
check that its answer shrinks back to the input, and still be wrong about the details.

## Where can new detail come from?

If the detail is not in the small image, a method has to bring it from somewhere else. The course follows three
answers:

- **Neighboring pixels.** Interpolation, such as bicubic, spreads the pixels the image already has. It adds no new
  information, which is why the whiskers disappeared.
- **More photos of the same scene.** Several slightly shifted shots record the scene at different points, so together
  they contain real extra detail. Phone cameras use this when you zoom.
- **Knowledge of what images look like.** A model trained on many photos learns, for example, that fur has fine strands,
  and draws them in. The result looks sharper, but the new detail is an educated guess, not a measurement.

Each answer trades faithfulness to the input against realism in its own way. The course starts with the simplest one.

**Next →** [Lesson 2 · Run your first upscale](02-first-upscale.md): reproduce the enlargement above on your own
computer.
{ .bb-next }

??? note "Further reading"
    - Wikipedia, [*Super-resolution imaging*](https://en.wikipedia.org/wiki/Super-resolution_imaging): a short overview,
      including optical techniques that this course does not cover.
    - **Moser et al.** (TPAMI 2023) — [*Hitchhiker's Guide to Super-Resolution: Introduction and Recent Advances*](https://arxiv.org/abs/2209.13131):
      a survey of modern methods, best read after the core course.

*Photo: "Chelsea the cat" by Stefan van der Walt, released under CC0, from the scikit-image sample images.*
{ .bb-prereq }
