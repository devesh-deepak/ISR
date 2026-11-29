---
description: "Compute PSNR by hand, then compare all three enlargements against the original."
status: done
needs: Python, Pillow, and NumPy       # shown with the lesson on the home page
time: 20 min
hide:
  - footer
---

# Measure it with PSNR

PSNR (peak signal-to-noise ratio) summarizes how closely an enlargement matches the original pixel values. You will
calculate it by hand for two pixels, then score the three cat enlargements from Lesson 2.
{ .bb-lead }

**Before this** · Run [Lesson 2](02-first-upscale.md) to make the three images you will score.
{ .bb-prereq }

## PSNR in two steps

### 1. Measure the error in the pixel values

Subtract the reference value from the estimate at each position, square the difference, and average the squares.
The result is the *mean squared error* (MSE). Squaring keeps positive and negative errors from canceling and gives
larger errors more weight. In RGB, each pixel contributes three differences, one per channel.

Take two grayscale pixels with reference values `[100, 100]` and estimates `[96, 104]`. The differences are −4 and
+4. Each square is 16, so the MSE is $(16 + 16)/2 = 16$.

### 2. Express that error relative to the pixel range

Divide the squared *peak* by the MSE, then use a logarithm to express the ratio in decibels (dB). Here the peak is
255 because the values are 8-bit and range from 0 to 255. For images scaled to the range $[0,1]$, the peak is 1.

$$
\mathrm{PSNR} = 10 \log_{10} \frac{\mathrm{peak}^2}{\mathrm{MSE}}
$$

For the two pixels, $10\log_{10}(255^2/16) \approx 36.1~\mathrm{dB}$. At a fixed peak, halving the MSE doubles
the ratio inside the logarithm and adds about 3 dB, since $10\log_{10}(2) \approx 3.01$. A perfect match has an
MSE of zero, so the score is reported as infinite.

Use images of the same size with matching channels and aligned content. Each comparison pairs the same row,
column, and channel in the two images. Compare methods at the same peak and on the same region of the reference.

## Score your cat images

Work in the folder from Lesson 2 and install NumPy.

```bash
python -m pip install numpy
```

Save the helper as `psnr.py`. It converts the arrays to floating point before subtracting. In 8-bit unsigned
arithmetic, $96-100$ would wrap around to 252. [Download `psnr.py`](../assets/code/psnr.py){ download="psnr.py" }

```python title="psnr.py"
--8<-- "assets/code/psnr.py"
```

Then save `score_cat.py` and run `python score_cat.py`. [Download `score_cat.py`](../assets/code/score_cat.py){ download="score_cat.py" }

```python title="score_cat.py"
--8<-- "assets/code/score_cat.py"
```

```text
cat-nearest.png  26.83 dB
cat-bilinear.png 27.94 dB
cat-bicubic.png  28.55 dB
```

These scores average over the full 256 × 256 image and all three RGB channels, using values from 0 to 255. Bilinear
lands between nearest neighbor and bicubic. Bicubic's 1.72 dB lead over nearest neighbor corresponds to about 33%
lower MSE. The mean squared error drops from about 134.8 to 90.7.

??? question "If you score only the whiskers, will the bicubic result still get 28.55 dB?"
    The score will depend on the errors in that crop. The full-image score also includes the eyes, fur, and background.

??? question "If the MSE falls to a quarter of its value, how much does the PSNR change?"
    It rises by about 6 dB, because 10 · log₁₀(4) ≈ 6.02.

## Read PSNR alongside the image { #what-psnr-does-not-tell-you }

Imagine a sharp edge on a row of four pixels with values `[0, 0, 100, 100]`. A blurry estimate of `[0, 25, 75, 100]`
is off by 25 at two positions, for an MSE of 312.5. A sharp edge shifted right by one pixel gives `[0, 0, 0, 100]`.
One error of 100 makes its MSE 2,500. PSNR favors the softer edge here because its values are closer at the same
positions. Look at matching crops too, so you can see where a method blurs an edge or shifts a detail. See
[Chapter 6 · Measuring quality](../02-classical/06-first-metrics.md) and
[Chapter 25 · Why PSNR-optimal looks blurry](../06-perceptual-real-world/25-perception-distortion.md).

## Optional: when the scored region changes the winner

Compare nearest neighbor and bicubic on a *zone plate*, a test image whose rings get finer toward the edges.
Download both files into the same folder.

- [zoneplate-lr.png](../assets/img/lessons/zoneplate-lr.png){ download="zoneplate-lr.png" } — the 64 × 64 input
- [zoneplate-hr.png](../assets/img/lessons/zoneplate-hr.png){ download="zoneplate-hr.png" } — the 256 × 256 original

Before you run the script, compare each enlargement with the original inside the box and across the whole image.
Which method looks closer in each region?

<figure class="bb-gallery bb-gallery--three" style="--item: 256px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![The original zone plate, with the center region outlined](../assets/img/lessons/zoneplate-original-box.png){ width="256" height="256" }<span class="bb-gallery__label">Original</span></div>
<div class="bb-gallery__item" markdown="span">![Nearest-neighbor enlargement of the zone plate](../assets/img/lessons/zoneplate-nearest-box.png){ width="256" height="256" }<span class="bb-gallery__label">Nearest neighbor</span></div>
<div class="bb-gallery__item" markdown="span">![Bicubic enlargement of the zone plate](../assets/img/lessons/zoneplate-bicubic-box.png){ width="256" height="256" }<span class="bb-gallery__label">Bicubic</span></div>
</div>
<figcaption>The whole 256 × 256 images. The box marks the center 64 × 64 region, rows and columns 96 to 159.</figcaption>
</figure>

Then save and run `score_zoneplate.py`. [Download `score_zoneplate.py`](../assets/code/score_zoneplate.py){ download="score_zoneplate.py" }

```python title="score_zoneplate.py"
--8<-- "assets/code/score_zoneplate.py"
```

```text
NEAREST  whole   9.31 dB
         center 13.15 dB
BICUBIC  whole   9.24 dB
         center 15.10 dB
```

Nearest neighbor scores 0.07 dB higher over the whole image. Inside the box, bicubic scores 1.95 dB higher. The
crops show the scored center enlarged four times.

<figure class="bb-gallery bb-gallery--three" style="--item: 256px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![Center of the original zone plate: smooth rings](../assets/img/lessons/zoneplate-center-original.png){ width="256" height="256" }<span class="bb-gallery__label">Original center</span></div>
<div class="bb-gallery__item" markdown="span">![Center of the nearest-neighbor enlargement: blocky rings](../assets/img/lessons/zoneplate-center-nearest.png){ width="256" height="256" }<span class="bb-gallery__label">Nearest neighbor · 13.15 dB</span></div>
<div class="bb-gallery__item" markdown="span">![Center of the bicubic enlargement: smooth rings close to the original](../assets/img/lessons/zoneplate-center-bicubic.png){ width="256" height="256" }<span class="bb-gallery__label">Bicubic · 15.10 dB</span></div>
</div>
<figcaption>The center 64 × 64 region of each image, enlarged four times, with its PSNR against the original's center.</figcaption>
</figure>

In the center, the wide rings survive shrinking and bicubic reconstructs smoother curves from those samples. Farther
out, shrinking blurs the fine rings toward gray and leaves some false patterns from aliasing. The center accounts
for only 1/16 of the image's pixels, so errors outside it drive most of the whole-image MSE. Report the image, region,
channels, and pixel range with each score so another reader can reproduce the comparison.

## You've finished the available lessons

Score the 80 × 80 region around the cat's left eye in all three enlargements, using rows and columns 30 through 109.
Does the ranking stay the same? How much does the gap between nearest neighbor and bicubic change?

??? tip "Show the code and the answer"
    Save `score_eye.py` next to `psnr.py` and run it. [Download `score_eye.py`](../assets/code/score_eye.py){ download="score_eye.py" }

    ```python title="score_eye.py"
    --8<-- "assets/code/score_eye.py"
    ```

    ```text
    nearest 24.03 dB
    bilinear 25.90 dB
    bicubic 27.06 dB
    ```

    The ranking stays the same. The gap grows from 1.72 dB on the whole image to 3.03 dB in the crop. At this
    scale, compare the curved edge of the eye, where nearest neighbor turns a smooth contour into steps.

Lesson 4, which runs a trained network on these same images, is being written. The
[course plan](course-plan.md) shows what comes after it.
{ .bb-next }

??? note "Further reading"
    - **Wang & Bovik** (IEEE Signal Processing Magazine 2009) — [*Mean squared error: Love it or leave it?*](https://doi.org/10.1109/MSP.2008.930649):
      why pixel error can mislead.
    - scikit-image, [*peak_signal_noise_ratio*](https://scikit-image.org/docs/stable/api/skimage.metrics.html#skimage.metrics.peak_signal_noise_ratio):
      a library version of the same score.
