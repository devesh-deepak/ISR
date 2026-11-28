---
description: "Score an enlargement against the original with PSNR, and learn what the number does and does not tell you."
status: done
needs: Python, Pillow, and NumPy       # shown with the lesson on the home page
time: 20 min
hide:
  - footer
---

# Measure it with PSNR

PSNR (peak signal-to-noise ratio) turns the pixel-by-pixel difference between two images into one number: higher means
closer to the reference. In this lesson you will reproduce two scores, 26.83 dB for nearest neighbor and 28.55 dB for
bicubic.
{ .bb-lead }

**Before this:** [Lesson 2](02-first-upscale.md) makes the two enlargements you will score.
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

PSNR only makes sense for *aligned* images: the same width and height, the same channels, and each pixel in one image
matching the pixel at the same position in the other.

## Score your cat images

Work in the folder from Lesson 2, and install NumPy:

```bash
python -m pip install numpy
```

Save the score as `psnr.py`, or [download it](../assets/code/psnr.py){ download="psnr.py" }. It refuses images of
different sizes, and returns infinity for identical images, whose error is zero:

```python title="psnr.py"
--8<-- "assets/code/psnr.py"
```

Then save `score_cat.py` ([download](../assets/code/score_cat.py){ download="score_cat.py" }) and run
`python score_cat.py`:

```python title="score_cat.py"
--8<-- "assets/code/score_cat.py"
```

```text
cat-nearest.png  26.83 dB
cat-bicubic.png  28.55 dB
```

Bicubic is closer to the original, as the whiskers suggested in Lesson 2. A score means little without its conditions,
so state them every time. Here they are: all three color channels, the full 256 × 256 image, and pixel values from 0
to 255.

??? question "Your bicubic cat scored 28.55 dB. What does the higher score mean?"
    Over the region you scored, its pixels have a lower mean squared error against the original. It does not say
    whether the details look natural.

??? question "If the MSE falls to a quarter of its value, how much does the PSNR change?"
    It rises by about 6 dB, because 10 · log₁₀(4) ≈ 6.02.

## What PSNR does not tell you

PSNR measures pixel error, not how good an image looks. A slightly blurry image often scores higher than a sharper one
that puts its detail a pixel off. Chapter [6. Measuring quality](../02-classical/06-first-metrics.md) adds SSIM and
the conventions that make benchmark scores comparable, and
[25. Why PSNR-optimal looks blurry](../06-perceptual-real-world/25-perception-distortion.md) explains why the
sharpest-looking result often scores lower.

## Optional: when the scored region changes the winner

This second experiment teaches one more habit, and you can skip it. It uses a test image called a *zone plate*, whose
rings get finer toward the edges. Download both files into the same folder:

- [zoneplate-lr.png](../assets/img/lessons/zoneplate-lr.png){ download="zoneplate-lr.png" } — the 64 × 64 input
- [zoneplate-hr.png](../assets/img/lessons/zoneplate-hr.png){ download="zoneplate-hr.png" } — the 256 × 256 original

Before you run anything, compare each enlargement with the original twice: inside the box, and over the whole image.
Which method looks closer in each region?

<figure class="bb-gallery bb-gallery--three" style="--item: 256px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![The original zone plate, with the center region outlined](../assets/img/lessons/zoneplate-original-box.png){ width="256" height="256" }<span class="bb-gallery__label">Original</span></div>
<div class="bb-gallery__item" markdown="span">![Nearest-neighbor enlargement of the zone plate](../assets/img/lessons/zoneplate-nearest-box.png){ width="256" height="256" }<span class="bb-gallery__label">Nearest neighbor</span></div>
<div class="bb-gallery__item" markdown="span">![Bicubic enlargement of the zone plate](../assets/img/lessons/zoneplate-bicubic-box.png){ width="256" height="256" }<span class="bb-gallery__label">Bicubic</span></div>
</div>
<figcaption>The whole 256 × 256 images. The box marks the center 64 × 64 region, rows and columns 96 to 159.</figcaption>
</figure>

Then save and run `score_zoneplate.py` ([download](../assets/code/score_zoneplate.py){ download="score_zoneplate.py" }):

```python title="score_zoneplate.py"
--8<-- "assets/code/score_zoneplate.py"
```

```text
NEAREST  whole   9.31 dB
         center 13.15 dB
BICUBIC  whole   9.24 dB
         center 15.10 dB
```

The ranking flips. Over the whole image nearest neighbor scores slightly higher; in the center, bicubic wins clearly.
Here is the scored center of each image, enlarged four times:

<figure class="bb-gallery bb-gallery--three" style="--item: 256px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![Center of the original zone plate: smooth rings](../assets/img/lessons/zoneplate-center-original.png){ width="256" height="256" }<span class="bb-gallery__label">Original center</span></div>
<div class="bb-gallery__item" markdown="span">![Center of the nearest-neighbor enlargement: blocky rings](../assets/img/lessons/zoneplate-center-nearest.png){ width="256" height="256" }<span class="bb-gallery__label">Nearest neighbor · 13.15 dB</span></div>
<div class="bb-gallery__item" markdown="span">![Center of the bicubic enlargement: smooth rings close to the original](../assets/img/lessons/zoneplate-center-bicubic.png){ width="256" height="256" }<span class="bb-gallery__label">Bicubic · 15.10 dB</span></div>
</div>
<figcaption>The center 64 × 64 region of each image, enlarged four times, with its PSNR against the original's center.</figcaption>
</figure>

- **In the center**, the rings are wide enough to survive shrinking to 64 × 64, and bicubic redraws them smoothly.
- **Toward the edges**, the rings are finer than the small image can hold. Shrinking averaged them into gray with faint
  false rings, an effect called *aliasing*. Both enlargements are wrong there, and nearest neighbor happens to be
  slightly less wrong.

So report what you scored with every number: which images, which region, which channels, and the pixel range. And
don't conclude from one image that a method is better in general; papers average over standard test sets, as you'll
see in the core course.

## You've finished the available lessons

Try one more measurement on your own: score only the cat's left eye, rows and columns 30 to 109, in both enlargements.
Does bicubic still win, and by how much?

??? tip "Show the code and the answer"
    Save it next to `psnr.py`, or [download it](../assets/code/score_eye.py){ download="score_eye.py" }:

    ```python title="score_eye.py"
    --8<-- "assets/code/score_eye.py"
    ```

    ```text
    nearest 24.03 dB
    bicubic 27.06 dB
    ```

    Bicubic still wins, by a wider margin than on the whole image (3.03 dB against 1.72 dB): nearest neighbor's
    blocks do the most damage on the eye's curved edges and smooth shading.

Lesson 4, which runs a trained network on these same images, is being written. The
[course plan](course-plan.md) shows what comes after it.
{ .bb-next }

??? note "Further reading"
    - **Wang & Bovik** (IEEE Signal Processing Magazine 2009) — [*Mean squared error: Love it or leave it?*](https://doi.org/10.1109/MSP.2008.930649):
      why pixel error can mislead.
    - scikit-image, [*peak_signal_noise_ratio*](https://scikit-image.org/docs/stable/api/skimage.metrics.html#skimage.metrics.peak_signal_noise_ratio):
      a library version of the same score.
