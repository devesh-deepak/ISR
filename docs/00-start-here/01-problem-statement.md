---
description: "See what a small image loses when it is enlarged, and why no method can bring that detail back exactly."
status: done
---

# What is image super-resolution?

Super-resolution estimates what a higher-resolution image might look like from a smaller one. It cannot recover lost
detail exactly. It makes an informed guess from the evidence it has, and this course is about making better guesses.
{ .bb-lead }

## See what was lost

We shrank a sharp 256 × 256 photo of a cat to 64 × 64 pixels:

<figure markdown="span">
  ![The small input, 64 × 64 pixels](../assets/img/lessons/cat-small.png){ .no-lightbox width="64" height="64" }
  <figcaption>The small input: 64 × 64 pixels.</figcaption>
</figure>

Then we enlarged the small version back to 256 × 256 with *bicubic interpolation*, the standard way to resize an image,
and placed it next to the original:

<figure class="bb-compare" markdown="0">
  <div class="bb-compare__stage">
    <img class="no-lightbox" src="../../assets/img/lessons/cat-bicubic.png" alt="The small input enlarged four times with bicubic interpolation" data-label="Bicubic ×4" width="256" height="256">
    <img class="no-lightbox" src="../../assets/img/lessons/cat-original.png" alt="The original 256 × 256 photo" data-label="Original" width="256" height="256">
  </div>
  <figcaption>Left: the bicubic enlargement. Right: the original. Drag the handle, or select it and use the arrow keys, to compare the same spot.</figcaption>
</figure>

Look at the whiskers below the nose and at the striped fur between the eyes. In the original they are sharp. In the
enlargement they are smooth or gone. Bicubic interpolation restored the size of the image, but not its detail.

In [Lesson 2](02-first-upscale.md) you will make this enlargement yourself, with a few lines of Python.

## One gray pixel, two different originals

Shrinking an image averages neighboring pixels. Here are two 2 × 2 patches of gray values, where 0 is black and 255
is white:

<figure class="bb-patches" markdown="0">
<svg viewBox="0 0 520 190" role="img" aria-labelledby="bb-patches-title bb-patches-desc" xmlns="http://www.w3.org/2000/svg">
<title id="bb-patches-title">Two different 2 × 2 patches shrink to the same pixel</title>
<desc id="bb-patches-desc">Patch A has four pixels of value 100. Patch B is a checkerboard with two pixels of value 0 and two of value 200. Both average to 100, so both shrink to a single pixel of value 100.</desc>
<defs><marker id="bb-arrowhead" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"/></marker></defs>
<g shape-rendering="crispEdges">
<rect x="24" y="30" width="56" height="56" fill="#646464"/><rect x="80" y="30" width="56" height="56" fill="#646464"/>
<rect x="24" y="86" width="56" height="56" fill="#646464"/><rect x="80" y="86" width="56" height="56" fill="#646464"/>
<rect x="218" y="58" width="56" height="56" fill="#646464"/>
<rect x="384" y="30" width="56" height="56" fill="#000000"/><rect x="440" y="30" width="56" height="56" fill="#c8c8c8"/>
<rect x="384" y="86" width="56" height="56" fill="#c8c8c8"/><rect x="440" y="86" width="56" height="56" fill="#000000"/>
</g>
<g fill="none" stroke="currentColor" stroke-opacity=".5">
<rect x="24" y="30" width="112" height="112"/><rect x="218" y="58" width="56" height="56"/><rect x="384" y="30" width="112" height="112"/>
</g>
<g class="bb-cell-text" text-anchor="middle" dominant-baseline="central">
<text x="52" y="58" fill="#ffffff">100</text><text x="108" y="58" fill="#ffffff">100</text>
<text x="52" y="114" fill="#ffffff">100</text><text x="108" y="114" fill="#ffffff">100</text>
<text x="246" y="86" fill="#ffffff">100</text>
<text x="412" y="58" fill="#ffffff">0</text><text x="468" y="58" fill="#111111">200</text>
<text x="412" y="114" fill="#111111">200</text><text x="468" y="114" fill="#ffffff">0</text>
</g>
<line x1="146" y1="86" x2="206" y2="86" stroke="currentColor" stroke-width="2" marker-end="url(#bb-arrowhead)"/>
<line x1="374" y1="86" x2="286" y2="86" stroke="currentColor" stroke-width="2" marker-end="url(#bb-arrowhead)"/>
<g class="bb-svg-label" text-anchor="middle">
<text x="176" y="74">average</text><text x="330" y="74">average</text>
<text x="80" y="168" class="bb-svg-strong">Patch A</text><text x="440" y="168" class="bb-svg-strong">Patch B</text>
<text x="246" y="138" class="bb-svg-strong">One pixel</text>
</g>
</svg>
<figcaption>Patch A: (100 + 100 + 100 + 100) / 4 = 100. Patch B: (0 + 200 + 200 + 0) / 4 = 100. Both shrink to the same gray pixel.</figcaption>
</figure>

??? question "The small image has one pixel of value 100. Which patch did it come from?"
    Either one. Both fit the evidence exactly, and so do countless other patches whose four values average to 100.
    The small image keeps the average and loses everything else, so any method that enlarges it has to choose what to
    put back.

This is why super-resolution is called *ill-posed*: many different large images shrink to the same small one. A method
can check that its answer shrinks back to the input, and still be wrong about the details.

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

**Next →** [Lesson 2 · Run your first upscale](02-first-upscale.md): reproduce the bicubic enlargement above on your own
computer.
{ .bb-next }

??? note "Further reading"
    - Wikipedia, [*Super-resolution imaging*](https://en.wikipedia.org/wiki/Super-resolution_imaging): a short overview,
      including optical techniques that this course does not cover.
    - **Moser et al.** (TPAMI 2023) — [*Hitchhiker's Guide to Super-Resolution: Introduction and Recent Advances*](https://arxiv.org/abs/2209.13131):
      a survey of modern methods, best read after the core course.

*Photo: "Chelsea the cat" by Stefan van der Walt, released under CC0, from the scikit-image sample images.*
{ .bb-prereq }
