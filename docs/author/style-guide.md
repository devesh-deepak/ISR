---
description: "Course writing rules and components, with copy-ready source."
---

# Style guide

The blank lesson template is `templates/page-template.md`. The component examples show both the source and the result.

## Publishing rules

- `status: done` publishes a page. `planned` and `draft` pages appear only in `mkdocs serve`.
- Links to unpublished pages become grey text on the published site, with "(coming soon)" when they sit in running
  text, so you can link ahead freely.
- `!!! plan` boxes are author notes. They show in `mkdocs serve` and are removed from the published site.
- Files in `docs/author/` are never published.

## Lesson opening

Readers should meet the title, a two-sentence lead, and then the first example or action. Add `hide: [footer]` to a
lesson's front matter and end it with one Next block. Keep "Before this" only when the page needs a file or an idea
from an earlier one. Start-here lessons also set `needs:` and `time:`, which the home page shows under the lesson.

```markdown
---
description: "Enlarge a small image four times with bicubic interpolation."
status: done
needs: Python and Pillow
time: 15 min
hide:
  - footer
---

# Run your first upscale

You will enlarge a 64 × 64 image to 256 × 256 and compare it with the original.
{ .bb-lead }
```

You will enlarge a 64 × 64 image to 256 × 256 and compare it with the original.
{ .bb-lead }

## Explain every method intuitively

Start with what the method receives and what it computes. Describe the operation in everyday language, then work
through a small example a reader can follow by hand. When you introduce a formula, define its symbols and show how
they correspond to the example. Connect the operation to a visible result or a concrete failure case. When comparing
methods, use the same input so readers can see which step changes the output.

Use the shared symbols when introducing the images and scale factor from Lesson 1 onward. Write $y$ for the LR
input, $x$ for the HR original or reference, $\hat{x}$ for the HR estimate, and $s$ for the scale factor. Define
each symbol where the lesson first uses it. See the [course notation](../appendix/notation.md).

## Plan box (author only)

```markdown
!!! plan "Plan for this page"
    - Compare nearest, bilinear, and bicubic on the same crop.
```

!!! plan "Plan for this page"
    - Compare nearest, bilinear, and bicubic on the same crop.

## Code and downloads

Keep lesson code in `docs/assets/code/` and include it, so the page and the download can never disagree. Keep lines
under about 46 characters (38 inside a collapsible box) so they fit a phone without scrolling; on a laptop a
block widens for lines of up to about 85 characters. Show the exact output right after the code.

````markdown
Save this as `upscale.py`, or [download it](../assets/code/upscale.py){ download="upscale.py" }:

```python title="upscale.py"
;--8<-- "assets/code/upscale.py"
```
````

Remove the leading `;` in your page: it only stops this example from being included here.

### Colab notebook

A lesson that runs code can offer the same steps as a notebook, for readers without Python. Save it in
`docs/assets/notebooks/`, start it by downloading the lesson's files from the site, and run every cell once before
publishing. Colab opens the notebook straight from GitHub, so the button works after the next push.

```markdown
The notebook runs the examples in your browser and checks the hand calculation.

[:simple-googlecolab: Open notebook in Google Colab](https://colab.research.google.com/github/devesh-deepak/ISR/blob/main/docs/assets/notebooks/lesson-2-first-upscale.ipynb){ .md-button .bb-colab }
[Download the notebook](../assets/notebooks/lesson-2-first-upscale.ipynb){ download="lesson-2-first-upscale.ipynb" }
{ .bb-actions }
```

## Figure numbers

Every figure with a caption on a lesson or chapter page is numbered when the site is built, after the number in the
page's title: Lesson 2 has Figure 2.1, 2.2, and so on, and 5.2 Bicubic has Figure 5.2.1. Write only the caption; the
number is added in front of it. Each figure also gets an anchor, so the text can point to it:
`[Figure 2.3](#figure-2-3)`. Numbers follow the order of the figures on the page, so adding a figure renumbers
the ones after it.

## Gallery

Images side by side at the same crop and scale. Set `--item` to an exact multiple of the image size so pixels stay
sharp. Galleries of three or four become a swipeable row on phones.

```html
<figure class="bb-gallery bb-gallery--three" style="--item: 240px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![Nearest](../assets/img/lessons/cat-whiskers-nearest.png){ width="240" height="240" }<span class="bb-gallery__label">Nearest</span></div>
<div class="bb-gallery__item" markdown="span">![Bicubic](../assets/img/lessons/cat-whiskers-bicubic.png){ width="240" height="240" }<span class="bb-gallery__label">Bicubic</span></div>
<div class="bb-gallery__item" markdown="span">![Original](../assets/img/lessons/cat-whiskers-original.png){ width="240" height="240" }<span class="bb-gallery__label">Original</span></div>
</div>
<figcaption>The same 80 × 80 region, enlarged three times.</figcaption>
</figure>
```

<figure class="bb-gallery bb-gallery--three" style="--item: 240px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![Nearest](../assets/img/lessons/cat-whiskers-nearest.png){ width="240" height="240" }<span class="bb-gallery__label">Nearest</span></div>
<div class="bb-gallery__item" markdown="span">![Bicubic](../assets/img/lessons/cat-whiskers-bicubic.png){ width="240" height="240" }<span class="bb-gallery__label">Bicubic</span></div>
<div class="bb-gallery__item" markdown="span">![Original](../assets/img/lessons/cat-whiskers-original.png){ width="240" height="240" }<span class="bb-gallery__label">Original</span></div>
</div>
<figcaption>The same 80 × 80 region, enlarged three times.</figcaption>
</figure>

## Before and after comparison

Drag the handle or use the arrow keys. Without JavaScript, readers see both images side by side, so the caption names
the left and right image; the script adds the drag instruction itself. Both images need the `no-lightbox` class and
the same size. The `src` paths are relative to the page's URL, which is one folder deeper than the Markdown file.

```html
<figure class="bb-compare" markdown="0">
  <div class="bb-compare__stage">
    <img class="no-lightbox" src="../../assets/img/lessons/cat-bicubic.png"
         alt="Bicubic enlargement" data-label="Bicubic ×4" width="256" height="256">
    <img class="no-lightbox" src="../../assets/img/lessons/cat-original.png"
         alt="Original" data-label="Original" width="256" height="256">
  </div>
  <figcaption><span>Left: bicubic ×4. Right: the original.</span></figcaption>
</figure>
```

<figure class="bb-compare" markdown="0">
  <div class="bb-compare__stage">
    <img class="no-lightbox" src="../../assets/img/lessons/cat-bicubic.png" alt="Bicubic enlargement" data-label="Bicubic ×4" width="256" height="256">
    <img class="no-lightbox" src="../../assets/img/lessons/cat-original.png" alt="Original" data-label="Original" width="256" height="256">
  </div>
  <figcaption><span>Left: bicubic ×4. Right: the original.</span></figcaption>
</figure>

## Quick checks, next step, and further reading

```markdown
??? question "Why can't bicubic restore the whiskers?"
    The small image only keeps their average. Interpolation has nothing else to work with.

??? note "Further reading"
    - **Keys** (IEEE TASSP 1981) — [*Cubic convolution interpolation*](https://doi.org/10.1109/TASSP.1981.1163711)

[**Next** Lesson 3 · Compare upscaling methods with PSNR](../00-start-here/03-measure-psnr.md){ .bb-next }
```

??? question "Why can't bicubic restore the whiskers?"
    The small image only keeps their average. Interpolation has nothing else to work with.

??? note "Further reading"
    - **Keys** (IEEE TASSP 1981) — [*Cubic convolution interpolation*](https://doi.org/10.1109/TASSP.1981.1163711)

[**Next** Lesson 3 · Compare upscaling methods with PSNR](../00-start-here/03-measure-psnr.md){ .bb-next }

End every lesson with the Next link: the next lesson's title only, as the last line of the page. It sits in
the bottom right corner.

## Math

```markdown
$$
\mathrm{PSNR} = 10 \log_{10} \frac{\mathrm{peak}^2}{\mathrm{MSE}}
$$
```

$$
\mathrm{PSNR} = 10 \log_{10} \frac{\mathrm{peak}^2}{\mathrm{MSE}}
$$

## Tables and diagrams

Keep tables to three or four short columns so they fit a phone screen. Put numbers that readers must read in HTML or
Markdown text rather than inside an image, so they keep their size on small screens.

````markdown
```mermaid
flowchart LR
  HR["Original"] --> B["blur"] --> D["shrink"] --> N["noise"] --> LR["Small image"]
```
````

```mermaid
flowchart LR
  HR["Original"] --> B["blur"] --> D["shrink"] --> N["noise"] --> LR["Small image"]
```

### Drawn diagrams

For a diagram with exact numbers or curves, draw SVG panels with a script and include them inline, so their colors
follow the light or dark theme. `tools/interpolation_diagrams.py` draws the Lesson 2 panels into
`docs/assets/diagrams/`; reuse its helpers for a new diagram, and color everything with its `bbd-*` classes. Put up to
three panels in a figure: they sit side by side on wide screens and stack on phones, so name each panel by its title in
the caption rather than by its position.

````markdown
<figure class="bb-diagram" markdown="0">
  <div class="bb-diagram__panels" data-search-exclude="true">
;--8<-- "assets/diagrams/bilinear-weights.svg"
  </div>
  <figcaption><strong>Weight by distance:</strong> the nearer pixel gets ¾ and the farther one ¼.</figcaption>
</figure>
````

<figure class="bb-diagram" markdown="0">
  <div class="bb-diagram__panels" data-search-exclude="true">
--8<-- "assets/diagrams/bilinear-weights.svg"
  </div>
  <figcaption><strong>Weight by distance:</strong> the nearer pixel gets ¾ and the farther one ¼.</figcaption>
</figure>
