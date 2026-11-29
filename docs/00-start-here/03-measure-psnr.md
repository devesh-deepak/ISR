---
description: "Compute PSNR by hand, then score three interpolation methods against the same high-resolution reference."
status: done
needs: Python, Pillow, and NumPy       # shown with the lesson on the home page
time: 20 min
hide:
  - footer
---

# Measure it with PSNR

Peak signal-to-noise ratio (PSNR) measures how closely an output matches the pixel values of a high-resolution
(HR) reference. Calculate it by hand for two pixels, then compare the three interpolation methods from Lesson 2.
{ .bb-lead }

Run [Lesson 2](02-first-upscale.md) to generate the three output images.
{ .bb-prereq }

## PSNR in two steps

### 1. Compute the mean squared error { #1-measure-the-error-in-the-pixel-values }

Subtract each reference value from the corresponding output value, square the difference, and average the
squared differences. This is the *mean squared error* (MSE). Squaring keeps positive and negative errors from
canceling and makes larger errors count more. For an RGB image, include one difference per color channel at each
pixel.

Take two grayscale pixels with reference values `[100, 100]` and output values `[96, 104]`. The errors are $-4$
and $+4$. Each square is 16, so the MSE is $(16 + 16)/2 = 16$.

### 2. Convert MSE to PSNR { #2-express-that-error-relative-to-the-pixel-range }

For a pixel range that starts at zero, the *peak* is the largest allowed pixel value. Use 255 for 8-bit values
in $[0,255]$ and 1 for values normalized to $[0,1]$. Divide the squared peak by the MSE and express the ratio in
decibels (dB).

$$
\mathrm{PSNR} = 10 \log_{10} \frac{\mathrm{peak}^2}{\mathrm{MSE}}
$$

For the two pixels, $10\log_{10}(255^2/16) \approx 36.1~\mathrm{dB}$. At a fixed peak, halving the MSE doubles
the ratio inside the logarithm and adds about 3 dB, since $10\log_{10}(2) \approx 3.01$. A perfect match has an
MSE of zero, so the score is reported as infinite.

PSNR assumes the output and reference are aligned, so the same row, column, and channel describe the same scene
location and color component. Use the same dimensions, channel order, pixel range, and evaluation region for
each method.

## Score your cat images

Put `cat-original.png` and the three output PNGs from Lesson 2 in one local folder. If you used Colab, download
these files first. Install NumPy in your local Python environment.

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

For each output, compute one MSE over the full 256 × 256 image and all three RGB channels, then convert it to
PSNR using a peak of 255. On this image, bicubic scores 1.72 dB higher than nearest neighbor. That corresponds to
about 33% lower MSE, from 134.8 to 90.7.

??? question "If you score only the whiskers, will the bicubic result still get 28.55 dB?"
    The crop has its own MSE. The full-image MSE also includes errors around the eyes, fur, and background.

??? question "If the MSE falls to a quarter of its value, how much does the PSNR change?"
    At the same peak, it rises by about 6 dB because $10\log_{10}(4) \approx 6.02$.

## Read PSNR alongside the image { #what-psnr-does-not-tell-you }

Take a sharp reference edge with values `[0, 0, 100, 100]`. A blurred output of `[0, 25, 75, 100]` has two errors
of magnitude 25, for an MSE of 312.5. A sharp edge shifted one pixel right gives `[0, 0, 0, 100]` and an MSE of
2,500. PSNR favors the blurred output here because it has lower error at corresponding pixel positions. Inspect
matching crops to tell whether a method blurs an edge or shifts it. See
[Chapter 6 · Measuring quality](../02-classical/06-first-metrics.md) and
[Chapter 25 · Why PSNR-optimal looks blurry](../06-perceptual-real-world/25-perception-distortion.md).

## Optional · PSNR on a center crop { #optional-when-the-scored-region-changes-the-winner }

Compare nearest neighbor and bicubic on a grayscale *zone plate*, a test image whose rings get finer toward the
edges. Download both files into the same folder.

- 64 × 64 LR input. [Download `zoneplate-lr.png`](../assets/img/lessons/zoneplate-lr.png){ download="zoneplate-lr.png" }
- 256 × 256 HR reference. [Download `zoneplate-hr.png`](../assets/img/lessons/zoneplate-hr.png){ download="zoneplate-hr.png" }

Compare each output with the reference inside the box and across the full image. Which looks closer in each region?

<figure class="bb-gallery bb-gallery--three" style="--item: 256px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![Reference zone plate with the center crop outlined](../assets/img/lessons/zoneplate-original-box.png){ width="256" height="256" }<span class="bb-gallery__label">HR reference</span></div>
<div class="bb-gallery__item" markdown="span">![Nearest-neighbor output with stepped rings](../assets/img/lessons/zoneplate-nearest-box.png){ width="256" height="256" }<span class="bb-gallery__label">Nearest neighbor</span></div>
<div class="bb-gallery__item" markdown="span">![Bicubic output with smoother center rings](../assets/img/lessons/zoneplate-bicubic-box.png){ width="256" height="256" }<span class="bb-gallery__label">Bicubic</span></div>
</div>
<figcaption>Full 256 × 256 images with the 64 × 64 center crop marked. The crop covers rows and columns 96 through 159, counting from zero.</figcaption>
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

Nearest neighbor scores 0.07 dB higher on the full image. Bicubic scores 1.95 dB higher on the center crop.
Both comparisons use 8-bit grayscale values and a peak of 255.

<figure class="bb-gallery bb-gallery--three" style="--item: 256px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![Center of the reference zone plate with smooth rings](../assets/img/lessons/zoneplate-center-original.png){ width="256" height="256" }<span class="bb-gallery__label">HR reference</span></div>
<div class="bb-gallery__item" markdown="span">![Nearest-neighbor center crop with blocky rings](../assets/img/lessons/zoneplate-center-nearest.png){ width="256" height="256" }<span class="bb-gallery__label">Nearest neighbor · 13.15 dB</span></div>
<div class="bb-gallery__item" markdown="span">![Bicubic center crop with rounder rings](../assets/img/lessons/zoneplate-center-bicubic.png){ width="256" height="256" }<span class="bb-gallery__label">Bicubic · 15.10 dB</span></div>
</div>
<figcaption>Matching 64 × 64 center crops shown at ×4 magnification. Each score uses the crop at its original 64 × 64 size.</figcaption>
</figure>

The widely spaced rings near the center survive downsampling, and bicubic interpolation preserves their smooth
shape. Farther out, the fine rings blend toward gray and aliasing creates false patterns. The center crop covers
only 1/16 of the pixels, so the outer region has much more influence on the full-image MSE. To make a score
reproducible, report the LR input, HR reference, method and scale, crop, channels, and pixel range.

## Exercise · Score a crop around the eye { #youve-finished-the-available-lessons }

Score the 80 × 80 crop around the eye on the left side of the image. Use rows and columns 30 through 109,
counting from zero, in all three outputs and the reference. How does the PSNR gap between nearest neighbor and
bicubic change?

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

    The gap grows from 1.72 dB on the full image to 3.03 dB on the crop. Zoom in on the eye to see the stair-step
    edge produced by nearest-neighbor interpolation.

The next planned lesson compares a trained super-resolution model with the bicubic baseline.

??? note "Further reading"
    - **Wang & Bovik** (IEEE Signal Processing Magazine 2009) — [*Mean squared error: Love it or leave it?*](https://doi.org/10.1109/MSP.2008.930649):
      why pixel error can mislead.
    - scikit-image, [*peak_signal_noise_ratio*](https://scikit-image.org/docs/stable/api/skimage.metrics.html#skimage.metrics.peak_signal_noise_ratio):
      a library version of the same score.

[**Next** Course plan](course-plan.md){ .bb-next }
