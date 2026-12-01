---
description: "Measure pixel errors by hand, then use PSNR to compare the three upscaling methods on the cat photo."
status: done
needs: Python, Pillow, and NumPy       # shown with the lesson on the home page
time: 20 min
hide:
  - footer
---

# Compare upscaling methods with PSNR { #measure-it-with-psnr }

Which upscaling method gives pixel values closest to the original? Calculate peak signal-to-noise ratio (PSNR)
for two pixels by hand, then use it to score each of the three cat images from Lesson 2.
{ .bb-lead }

Run [Lesson 2](02-first-upscale.md) to generate the three output images.
{ .bb-prereq }

## PSNR in two steps

Compare a high-resolution (HR) estimate $\hat{x}$ with the HR reference $x$. Check that the images line up and
have the same dimensions and channel order. Each pair of values should describe the same location and color
channel. All three estimates here come from the same low-resolution (LR) input $y$ at scale factor $s=4$.

### 1. Compute the mean squared error { #1-measure-the-error-in-the-pixel-values }

Take two grayscale pixels. In the reference, $x=[100,100]$. In the estimate, $\hat{x}=[96,104]$. Subtract the
reference from the estimate at each position. That gives errors of $-4$ and $+4$.

Square the errors before averaging so positive and negative errors can't cancel. Here both squared errors are
16, so the *mean squared error* is $\mathrm{MSE}=(16+16)/2=16$. In general, $x_i$ and $\hat{x}_i$ are the
reference and estimated values at position $i$, and $N$ is the total number of values compared.

$$
\mathrm{MSE} = \frac{1}{N}\sum_{i=1}^{N}(\hat{x}_i-x_i)^2.
$$

A grayscale pixel contributes one value to the sum. An RGB pixel contributes three, one per channel.

### 2. Convert MSE to PSNR { #2-express-that-error-relative-to-the-pixel-range }

PSNR compares the squared *peak* with the MSE. For the 8-bit images here, the peak is 255, the largest value
the format can store. If pixel values are normalized to $[0,1]$, use a peak of 1. The logarithm expresses the
ratio in decibels (dB).

$$
\mathrm{PSNR} = 10 \log_{10} \frac{\mathrm{peak}^2}{\mathrm{MSE}}
$$

The two-pixel example gives $10\log_{10}(255^2/16)\approx 36.1~\mathrm{dB}$. At a fixed peak, a higher PSNR
means a smaller MSE. Halving the MSE doubles the ratio and adds about 3 dB. If $\hat{x}$ matches $x$ exactly,
the MSE is zero and PSNR is reported as $+\infty$.

## Score your cat images

Put the HR reference `cat-original.png` and the three output PNGs from Lesson 2 in one local folder. If you used
Colab, download these four files from your notebook session. Install NumPy in your local Python environment.

```bash
python -m pip install numpy
```

Save the helper as `psnr.py`. It takes the estimate $\hat{x}$ and the reference $x$ and returns one PSNR score.
It converts the values to floating point so subtraction can produce negative errors such as $96-100=-4$.
[Download `psnr.py`](../assets/code/psnr.py){ download="psnr.py" }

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

Each score comes from one MSE over the full 256 × 256 image. That is $N=256\times256\times3$ values for RGB,
with a peak of 255. Bicubic has the highest PSNR on this image. Its MSE is about 33% lower than nearest
neighbor's, which gives it a 1.72 dB lead.

??? question "If you score only the whiskers, will the bicubic result still get 28.55 dB?"
    The crop has its own MSE. The full-image MSE also includes errors around the eyes, fur, and background.

??? question "If the MSE falls to a quarter of its value, how much does the PSNR change?"
    At the same peak, it rises by about 6 dB because $10\log_{10}(4) \approx 6.02$.

## Read PSNR alongside the image { #what-psnr-does-not-tell-you }

Take a sharp edge in the reference $x$ with values `[0, 0, 100, 100]`. A blurred estimate of `[0, 25, 75, 100]`
has two errors of magnitude 25 and an MSE of 312.5. A sharp estimate shifted one pixel right gives
`[0, 0, 0, 100]` and an MSE of 2,500. The blurred estimate scores higher because its values are closer at the
same positions. Inspect matching crops to see whether a method blurs an edge or shifts it. See
[Chapter 6 · Measuring quality](../02-classical/06-first-metrics.md) and
[Chapter 25 · Why PSNR-optimal looks blurry](../06-perceptual-real-world/25-perception-distortion.md).

## Optional · PSNR on a center crop { #optional-when-the-scored-region-changes-the-winner }

Compare nearest neighbor and bicubic on a grayscale *zone plate*, a test image whose rings get finer toward the
edges. Download both files into the same folder.

- 64 × 64 LR input $y$. [Download `zoneplate-lr.png`](../assets/img/lessons/zoneplate-lr.png){ download="zoneplate-lr.png" }
- 256 × 256 HR reference $x$. [Download `zoneplate-hr.png`](../assets/img/lessons/zoneplate-hr.png){ download="zoneplate-hr.png" }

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
    - **Wang and Bovik** (IEEE Signal Processing Magazine 2009) — [*Mean squared error: Love it or leave it?*](https://doi.org/10.1109/MSP.2008.930649):
      why pixel error can mislead.
    - scikit-image, [*peak_signal_noise_ratio*](https://scikit-image.org/docs/stable/api/skimage.metrics.html#skimage.metrics.peak_signal_noise_ratio):
      a library version of the same score.

[**Next** Course plan](course-plan.md){ .bb-next }
