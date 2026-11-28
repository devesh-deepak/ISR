---
description: "Writing components used in the course, with copy-ready source."
---

# Style guide

Every component below shows its source, then the result. The
blank lesson template is `templates/page-template.md`.

## Publishing rules

- `status: done` publishes a page. `planned` and `draft` pages appear only in `mkdocs serve`.
- Links to unpublished pages turn into grey text on the published site, so you can link ahead freely.
- `!!! plan` boxes are author notes. They show in `mkdocs serve` and are removed from the published site.
- Files in `docs/author/` are never published.

## Lesson opening

Start with the plain-language answer, then one short prerequisite line.

```markdown
# Run your first upscale

You will enlarge a 64 × 64 image to 256 × 256 with bicubic interpolation and compare it with the original.
{ .bb-lead }

**Before this:** [Lesson 1 · What is super-resolution?](../00-start-here/01-problem-statement.md)
{ .bb-prereq }
```

You will enlarge a 64 × 64 image to 256 × 256 with bicubic interpolation and compare it with the original.
{ .bb-lead }

**Before this:** [Lesson 1 · What is super-resolution?](../00-start-here/01-problem-statement.md)
{ .bb-prereq }

## Plan box (author only)

```markdown
!!! plan "Plan for this page"
    - Compare nearest, bilinear, and bicubic on the same crop.
```

!!! plan "Plan for this page"
    - Compare nearest, bilinear, and bicubic on the same crop.

## Quick checks and further reading

Put self-checks right after the example they test, and papers at the very end, collapsed.

```markdown
??? question "Why can't bicubic restore the whiskers?"
    The small image only keeps their average. Interpolation has nothing else to work with.

??? note "Further reading"
    - **Keys** (IEEE TASSP 1981) — [*Cubic convolution interpolation*](https://doi.org/10.1109/TASSP.1981.1163711)
```

??? question "Why can't bicubic restore the whiskers?"
    The small image only keeps their average. Interpolation has nothing else to work with.

??? note "Further reading"
    - **Keys** (IEEE TASSP 1981) — [*Cubic convolution interpolation*](https://doi.org/10.1109/TASSP.1981.1163711)

## Next step

End every lesson by naming the next useful task.

```markdown
**Next →** [Lesson 3 · Measure it with PSNR](../00-start-here/03-measure-psnr.md): put a number on how close you got.
{ .bb-next }
```

**Next →** [Lesson 3 · Measure it with PSNR](../00-start-here/03-measure-psnr.md): put a number on how close you got.
{ .bb-next }

## Math

```markdown
$$
\mathrm{PSNR} = 10 \log_{10} \frac{\text{peak}^2}{\mathrm{MSE}}
$$
```

$$
\mathrm{PSNR} = 10 \log_{10} \frac{\text{peak}^2}{\mathrm{MSE}}
$$

## Code

Keep beginner code under about 60 characters per line so it fits a phone screen, and show the expected output right after it.

````markdown
```python title="upscale.py"
from PIL import Image

small = Image.open("cat-small.png")
big = small.resize((256, 256), Image.Resampling.BICUBIC)
print(big.size)
```
````

```python title="upscale.py"
from PIL import Image

small = Image.open("cat-small.png")
big = small.resize((256, 256), Image.Resampling.BICUBIC)
print(big.size)
```

## Figures

Put images in `docs/assets/img/<topic>/`. Show compared images at the same crop and the same display size.

```markdown
<figure markdown="span">
  ![Zone plate](../assets/img/lessons/zoneplate-hr.png){ width="256" }
  <figcaption>A zone plate: the rings get finer away from the center.</figcaption>
</figure>
```

<figure markdown="span">
  ![Zone plate](../assets/img/lessons/zoneplate-hr.png){ width="256" }
  <figcaption>A zone plate: the rings get finer away from the center.</figcaption>
</figure>

## Before and after comparison

Drag the handle or use the arrow keys. Without JavaScript, readers see both images side by side, so the caption should
name the left and right image. Both images need the `no-lightbox` class and the same size. The `src` paths are relative
to the page's URL, which is one folder deeper than the Markdown file.

```html
<figure class="bb-compare" markdown="0">
  <div class="bb-compare__stage">
    <img class="no-lightbox" src="../../assets/img/lessons/cat-bicubic.png"
         alt="Bicubic enlargement" data-label="Bicubic ×4" width="256" height="256">
    <img class="no-lightbox" src="../../assets/img/lessons/cat-original.png"
         alt="Original" data-label="Original" width="256" height="256">
  </div>
  <figcaption>Left: bicubic ×4. Right: the original.</figcaption>
</figure>
```

<figure class="bb-compare" markdown="0">
  <div class="bb-compare__stage">
    <img class="no-lightbox" src="../../assets/img/lessons/cat-bicubic.png" alt="Bicubic enlargement" data-label="Bicubic ×4" width="256" height="256">
    <img class="no-lightbox" src="../../assets/img/lessons/cat-original.png" alt="Original" data-label="Original" width="256" height="256">
  </div>
  <figcaption>Left: bicubic ×4. Right: the original.</figcaption>
</figure>

## Tables

Keep tables to three or four short columns so they fit a phone screen.

## Diagrams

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
