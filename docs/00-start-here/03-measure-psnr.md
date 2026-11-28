---
description: "Score an enlargement against the original with PSNR, and see why the region you score can change which method wins."
status: done
---

# Measure it with PSNR

PSNR (peak signal-to-noise ratio) compares an image with a reference pixel by pixel and turns the difference into one
number. Higher means closer to the reference. It is the most common score in super-resolution papers.
{ .bb-lead }

**Before this:** [Lesson 2 · Run your first upscale](02-first-upscale.md)
{ .bb-prereq }

## PSNR in two steps

1. Subtract the two images pixel by pixel, square the differences, and average them. The result is the *mean squared
   error* (MSE).
2. Compare it with the largest possible pixel value, the *peak*: 255 for ordinary 8-bit images.

$$
\mathrm{PSNR} = 10 \log_{10} \frac{\mathrm{peak}^2}{\mathrm{MSE}}
$$

The result is in decibels (dB). A worked example with two pixels: the original is `[100, 100]` and the enlargement is
`[96, 104]`. The errors are −4 and +4, so MSE = (16 + 16) / 2 = 16, and PSNR = 10 · log₁₀(255² / 16) ≈ 36.1 dB.
Halving the MSE adds about 3 dB. A perfect copy has an MSE of 0 and an infinite PSNR.

## Score your cat images

Work in the folder from Lesson 2. Install NumPy:

```bash
pip install numpy
```

Then save this as `score_cat.py`:

```python title="score_cat.py"
import numpy as np
from PIL import Image

def psnr(image, reference, peak=255.0):
    a = np.asarray(image, dtype=np.float64)
    b = np.asarray(reference, dtype=np.float64)
    mse = np.mean((a - b) ** 2)
    return 10 * np.log10(peak**2 / mse)

original = Image.open("cat-original.png")
for name in ["cat-nearest.png", "cat-bicubic.png"]:
    score = psnr(Image.open(name), original)
    print(f"{name:16s} {score:.2f} dB")
```

Running `python score_cat.py` prints:

```text
cat-nearest.png  26.83 dB
cat-bicubic.png  28.55 dB
```

Bicubic is closer to the original, as your eyes suggested in Lesson 2. A score means little without its conditions,
so state them every time. Here they are: all three color channels, the full 256 × 256 image, and pixel values from
0 to 255.

## The region you score can flip the ranking

Now try a test image called a *zone plate*, whose rings get finer toward the edges. Download both files into the same
folder:

- [zoneplate-lr.png](../assets/img/lessons/zoneplate-lr.png){ download } — the 64 × 64 input
- [zoneplate-hr.png](../assets/img/lessons/zoneplate-hr.png){ download } — the 256 × 256 original

<figure class="bb-triptych bb-triptych--three" markdown>
<div class="bb-triptych__item" markdown="span">![The original zone plate, with the center region outlined](../assets/img/lessons/zoneplate-original-box.png){ width="256" height="256" }<span class="bb-triptych__label">Original</span></div>
<div class="bb-triptych__item" markdown="span">![Nearest-neighbor enlargement of the zone plate](../assets/img/lessons/zoneplate-nearest-box.png){ width="256" height="256" }<span class="bb-triptych__label">Nearest neighbor</span></div>
<div class="bb-triptych__item" markdown="span">![Bicubic enlargement of the zone plate](../assets/img/lessons/zoneplate-bicubic-box.png){ width="256" height="256" }<span class="bb-triptych__label">Bicubic</span></div>
<figcaption>The box marks the center 64 × 64 region (rows and columns 96 to 159). Select an image to see it larger.</figcaption>
</figure>

Before you run anything, compare each enlargement with the original twice: once inside the box, and once over the
whole image. Which method looks closer in each region?

Then save and run this script:

```python title="score_zoneplate.py"
import numpy as np
from PIL import Image

def psnr(image, reference, peak=255.0):
    a = np.asarray(image, dtype=np.float64)
    b = np.asarray(reference, dtype=np.float64)
    mse = np.mean((a - b) ** 2)
    return 10 * np.log10(peak**2 / mse)

small = Image.open("zoneplate-lr.png")      # 64 x 64
original = Image.open("zoneplate-hr.png")   # 256 x 256
box = (slice(96, 160), slice(96, 160))      # the center

for method in ["NEAREST", "BICUBIC"]:
    big = small.resize((256, 256), Image.Resampling[method])
    a, b = np.asarray(big), np.asarray(original)
    whole, center = psnr(a, b), psnr(a[box], b[box])
    print(f"{method:8s} whole {whole:5.2f} dB", end="   ")
    print(f"center {center:5.2f} dB")
```

```text
NEAREST  whole  9.31 dB   center 13.15 dB
BICUBIC  whole  9.24 dB   center 15.10 dB
```

The ranking flips. Over the whole image nearest neighbor scores slightly higher; in the center, bicubic wins clearly.

- **In the center**, the rings are wide enough to survive shrinking to 64 × 64, and bicubic redraws them smoothly.
- **Toward the edges**, the rings are finer than the small image can hold. Shrinking averaged them into gray with faint
  false rings, an effect called *aliasing*. Both enlargements are wrong there, and nearest neighbor happens to be
  slightly less wrong.

Two habits follow from this. Report what you scored with every number: which images, which region, which channels, and
the pixel range. And don't conclude from one image that a method is better in general; papers average over standard
test sets, as you'll see in the core course.

??? question "Your bicubic cat scored 28.55 dB. What does the higher score mean?"
    On average, its pixel values are closer to the original's over the region you scored. It does not say whether the
    details look natural.

??? question "If the MSE falls to a quarter of its value, how much does the PSNR change?"
    It rises by about 6 dB, because 10 · log₁₀(4) ≈ 6.02.

## What PSNR does not tell you

PSNR measures pixel error, not how good an image looks. A slightly blurry image often scores higher than a sharper one
that puts its detail a pixel off. Chapter [6. Measuring quality](../02-classical/06-first-metrics.md) adds SSIM and the
conventions that make benchmark scores comparable, and
[25. Why PSNR-optimal looks blurry](../06-perceptual-real-world/25-perception-distortion.md) explains why the
sharpest-looking result often scores lower.

**Next →** [Lesson 4 · Your first learned model](04-first-learned-model.md) runs a trained network on these same images.
Until it is published, the [course plan](course-plan.md) shows what comes next.
{ .bb-next }

??? note "Further reading"
    - **Wang & Bovik** (IEEE Signal Processing Magazine 2009) — [*Mean squared error: Love it or leave it?*](https://doi.org/10.1109/MSP.2008.930649):
      why pixel error can mislead.
    - scikit-image, [*peak_signal_noise_ratio*](https://scikit-image.org/docs/stable/api/skimage.metrics.html#skimage.metrics.peak_signal_noise_ratio):
      a library version of the same score.
