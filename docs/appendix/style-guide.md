---
description: "Every writing component used in these notes, with copy-ready source."
---

# Style guide

A reference for writing pages. Each component shows its source and then the result. The empty page template lives in
`templates/page-template.md` in the repository.

## Front matter and status

Every syllabus page starts with front matter. `description` becomes the page summary for search engines and link
previews; `status` drives the progress tracker and the icons in the navigation.

```markdown
---
description: "Can one small CNN learn the whole patch-based pipeline end to end?"
status: draft        # planned | draft | done
---
```

## Guiding question and the at-a-glance box

```markdown
**Guiding question.** Can one small CNN learn the whole patch-based pipeline end to end?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [16. SRCNN](../04-cnn-architectures/16-srcnn.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.
    - **Era:** 2014
```

**Guiding question.** Can one small CNN learn the whole patch-based pipeline end to end?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [16. SRCNN](../04-cnn-architectures/16-srcnn.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.
    - **Era:** 2014

## Callouts

Use a small, consistent set:

| Purpose | Type | Example title |
| --- | --- | --- |
| Key idea | `tip` | "Key idea" |
| Pitfall | `warning` | "Pitfall" |
| Lab | `example` | "Lab: …" |
| Quick check | `question` | "Quick check" |
| Paper | `quote` | "From the paper" |
| Side note | `note` | any |

```markdown
!!! tip "Key idea"
    Predicting the residual (HR minus bicubic) is easier than predicting the whole image.

??? question "Quick check: why does VDSR use gradient clipping?"
    To train with a high learning rate without exploding gradients.
```

!!! tip "Key idea"
    Predicting the residual (HR minus bicubic) is easier than predicting the whole image.

??? question "Quick check: why does VDSR use gradient clipping?"
    To train with a high learning rate without exploding gradients.

## Math

Inline math uses `$…$` and display math uses `$$…$$`.

```markdown
The degradation model is $y = (x \ast k)\downarrow_s + n$, and MAP estimation solves

$$
\hat{x} = \arg\min_x \; \lVert Ax - y \rVert_2^2 + \lambda R(x).
$$
```

The degradation model is $y = (x \ast k)\downarrow_s + n$, and MAP estimation solves

$$
\hat{x} = \arg\min_x \; \lVert Ax - y \rVert_2^2 + \lambda R(x).
$$

## Code

````markdown
```python title="pixel_shuffle.py" hl_lines="4"
import torch

def pixel_shuffle(x: torch.Tensor, r: int) -> torch.Tensor:
    b, c, h, w = x.shape            # c = C * r * r
    x = x.view(b, c // r**2, r, r, h, w)
    return x.permute(0, 1, 4, 2, 5, 3).reshape(b, c // r**2, h * r, w * r)
```
````

```python title="pixel_shuffle.py" hl_lines="4"
import torch

def pixel_shuffle(x: torch.Tensor, r: int) -> torch.Tensor:
    b, c, h, w = x.shape            # c = C * r * r
    x = x.view(b, c // r**2, r, r, h, w)
    return x.permute(0, 1, 4, 2, 5, 3).reshape(b, c // r**2, h * r, w * r)
```

## Tabs for alternatives

```markdown
=== "PyTorch"
    `F.interpolate(x, scale_factor=4, mode="bicubic", antialias=False)`

=== "OpenCV"
    `cv2.resize(img, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC)`
```

=== "PyTorch"
    `F.interpolate(x, scale_factor=4, mode="bicubic", antialias=False)`

=== "OpenCV"
    `cv2.resize(img, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC)`

## Diagrams

````markdown
```mermaid
flowchart LR
  HR["HR image x"] --> B["blur k"] --> D["downsample ↓s"] --> N["+ noise n"] --> J["JPEG"] --> LR["LR image y"]
```
````

```mermaid
flowchart LR
  HR["HR image x"] --> B["blur k"] --> D["downsample ↓s"] --> N["+ noise n"] --> J["JPEG"] --> LR["LR image y"]
```

## Figures

Put images in `docs/assets/img/<chapter>/`. Click any figure to zoom.

```markdown
<figure markdown="span">
  ![Zone plate, ground truth](../assets/img/demo/zoneplate-hr.png){ width="256" }
  <figcaption>A zone plate: frequency increases with distance from the center.</figcaption>
</figure>
```

<figure markdown="span">
  ![Zone plate, ground truth](../assets/img/demo/zoneplate-hr.png){ width="256" }
  <figcaption>A zone plate: frequency increases with distance from the center.</figcaption>
</figure>

## Before and after comparison

Drag the divider. Both images must have the same size; give them the `no-lightbox` class.

```html
<div class="bb-compare" markdown="0">
  <img class="no-lightbox" src="../../assets/img/demo/zoneplate-bicubic-x4.png" alt="Bicubic ×4">
  <img class="no-lightbox" src="../../assets/img/demo/zoneplate-hr.png" alt="Ground truth">
</div>
<p class="bb-compare__caption">Left: bicubic ×4 from a 64 × 64 input · Right: ground truth</p>
```

<div class="bb-compare" markdown="0">
  <img class="no-lightbox" src="../../assets/img/demo/zoneplate-bicubic-x4.png" alt="Bicubic ×4">
  <img class="no-lightbox" src="../../assets/img/demo/zoneplate-hr.png" alt="Ground truth">
</div>
<p class="bb-compare__caption">Left: bicubic ×4 from a 64 × 64 input · Right: ground truth</p>

## Citations and footnotes

```markdown
Residual learning made 20-layer SR networks trainable.[^vdsr]

[^vdsr]: Kim, Lee & Lee, *Accurate image super-resolution using very deep convolutional networks*, CVPR 2016.
```

Residual learning made 20-layer SR networks trainable.[^vdsr]

[^vdsr]: Kim, Lee & Lee, *Accurate image super-resolution using very deep convolutional networks*, CVPR 2016.

## Abbreviations

Abbreviations defined in `includes/abbreviations.md` get a hover definition on every page automatically: PSNR, SSIM,
LPIPS, PSF, MAP, and many more. Add new ones to that file.
