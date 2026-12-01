---
description: "Combine blur, downsampling, noise, and compression into one degradation model, then compare benchmark degradations with real camera pipelines."
status: done
hide:
  - footer
---

# The degradation model

Which steps turn an HR image into an LR image, and how do we write them as one model? Build the standard model
$y = (x \ast k)\downarrow_s + n$ one stage at a time, then use it to make the inputs that SR benchmarks use.
{ .bb-lead }

**Before this:** [2. Sampling, aliasing, and blur](02-sampling-aliasing-blur.md)
{ .bb-prereq }

## Three LR versions of the same cat

Lesson 1 made its 64 × 64 input $y$ by downsampling the 256 × 256 HR cat $x$ with Pillow's bicubic filter. That rule
is one *degradation*: a recipe that turns $x$ into $y$. SR papers test their methods on a few standard ones. Each
image below applies one of them to the same cat at scale factor $s=4$.

<figure class="bb-gallery bb-gallery--three" style="--item: 256px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![BI: Lesson 1's bicubic input, with clear edges around the eyes](../assets/img/lessons/cat-small.png){ width="256" height="256" }<span class="bb-gallery__label">BI · bicubic</span></div>
<div class="bb-gallery__item" markdown="span">![BD: a slightly softer version of the same face](../assets/img/image-formation/degradation-bd.png){ width="256" height="256" }<span class="bb-gallery__label">BD · blur, then decimate</span></div>
<div class="bb-gallery__item" markdown="span">![DN: the bicubic input covered in colored speckles](../assets/img/image-formation/degradation-dn.png){ width="256" height="256" }<span class="bb-gallery__label">DN · bicubic, then noise</span></div>
</div>
<figcaption>Three 64 × 64 LR images made from the same HR cat at ×4, shown at 4× so that every LR pixel is a visible square. BD is a little softer than BI. In DN, noise hides most of the fur.</figcaption>
</figure>

- **BI** downsamples with the bicubic filter. It is exactly Lesson 1's `cat-small.png`.
- **BD** blurs $x$ with a 7 × 7 Gaussian kernel of standard deviation $\sigma=1.6$ pixels, then keeps one pixel from
  each 4 × 4 block.
- **DN** downsamples with the bicubic filter, then adds random noise with a standard deviation of 30 on the 0–255 scale.

The names come from the RDN paper (Zhang et al., CVPR 2018), which reports BD and DN at ×3. This page uses ×4 to match
the lessons.

## Write the degradation as one model

Lesson 1 wrote downsampling as $y = x\downarrow_s$. Most synthetic degradations add a blur before it and noise after it:

$$
y = (x \ast k)\downarrow_s + n.
$$

- $x$ is the HR image, here 256 × 256 pixels with three color channels.
- $k$ is the *blur kernel*, the point spread function from [Chapter 2](02-sampling-aliasing-blur.md) stored as a small
  grid of weights that sum to one. The *convolution* $x \ast k$ replaces every pixel with a weighted sum of its
  neighbors, using those weights. For BD, $k$ is the 7 × 7 Gaussian.
- $\downarrow_s$ keeps one pixel from each $s \times s$ block, so 256 × 256 becomes 64 × 64 at $s=4$. The center of a
  4 × 4 block falls between its two middle rows and columns, so the code below keeps the pixel at row and column 2
  of each block, counting from zero, one of the four pixels nearest the center.
- $n$ is *noise*: a random value added to every LR pixel. Gaussian noise with standard deviation σ puts about two
  thirds of these values between $-\sigma$ and $+\sigma$.

The blur comes first for a reason. Decimation alone would turn the finest patterns into false ones, and the blur is
the antialiasing filter from Chapter 2 that removes most of them beforehand.

BI fits the same form. Pillow's bicubic downsampling filters $x$ with the bicubic kernel from Lesson 2 stretched four
times, so each LR pixel is a weighted sum of 16 × 16 HR pixels. It then samples the center of each block: LR pixel $i$
sits at HR coordinate $4i+1.5$, the pixel-center convention from [Chapter 1](01-images-as-signals.md). Both BD's
Gaussian and the stretched bicubic kernel keep about half the contrast of a pattern at 0.125 cycles per pixel, the new
Nyquist limit at $s=4$. Below that limit the Gaussian removes more, which is why BD looks softer. DN is BI followed by
$n$.

Real images are also stored compressed. JPEG divides an image into 8 × 8 blocks and stores the coarse patterns of each
block more precisely than the fine ones, and it usually keeps color at half resolution. How much it changes a block
depends on what the block contains, so no kernel can describe it. It becomes one more step:

$$
y = \mathrm{JPEG}\big((x \ast k)\downarrow_s + n\big).
$$

```mermaid
flowchart LR
  X["HR x"] --> B["blur k"] --> D["decimate ↓s"] --> N["noise n"] --> J["JPEG"] --> Y["LR y"]
```

Even an 8-bit PNG degrades $y$ slightly. Rounding to whole numbers moves each value by up to half a level, and
clipping removes noise that would go below 0 or above 255.

## Build the stages in NumPy

Download the HR cat into a new folder. [Download `cat-original.png`](../assets/img/lessons/cat-original.png){ download="cat-original.png" }

Save `degrade.py` next to it and run `python degrade.py`. It uses NumPy and Pillow, as in Lesson 3.
[Download `degrade.py`](../assets/code/degrade.py){ download="degrade.py" }

```python title="degrade.py"
--8<-- "assets/code/degrade.py"
```

```text
noise after  blur: 29.9
noise before blur:  5.6
after, as 8-bit:   29.3
JPEG of clean y 30.67 dB
noisy y         18.78 dB
JPEG of noisy y 22.17 dB
```

Each stage is a function. `blur` applies the 7 × 7 Gaussian as two passes of 7 weights, along the rows and then along
the columns, because the 2D Gaussian is the product of two 1D ones. `decimate` is $\downarrow_s$, `noise` adds $n$, and
`jpeg` saves and reloads the image in memory. The script saves BD and DN from [Figure 3.1](#figure-3-1) as `cat-bd.png` and
`cat-dn.png`, and the three images below as `cat-after.png`, `cat-before.png`, and `cat-jpeg.png`.

<figure class="bb-gallery bb-gallery--three" style="--item: 256px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![BD with strong colored speckles](../assets/img/image-formation/degradation-after.png){ width="256" height="256" }<span class="bb-gallery__label">Noise after the blur</span></div>
<div class="bb-gallery__item" markdown="span">![BD with faint, fine-grained noise](../assets/img/image-formation/degradation-before.png){ width="256" height="256" }<span class="bb-gallery__label">Noise before the blur</span></div>
<div class="bb-gallery__item" markdown="span">![The speckled image after JPEG, with blotches of color](../assets/img/image-formation/degradation-jpeg.png){ width="256" height="256" }<span class="bb-gallery__label">Noise, then JPEG</span></div>
</div>
<figcaption>The same noise level, 30, added to BD after the blur and decimation or to the HR image before them. The third image is the first one saved as JPEG at quality 50. Each is 64 × 64, shown at 4×.</figcaption>
</figure>

### Where the noise enters

Noise added after the last stage reaches $y$ unchanged, so its measured standard deviation is 29.9, close to 30.
Added to $x$ before the blur, it is only 5.6. Each blurred value is a weighted sum of 49 independent noise values with
weights $k_{ij}$, so its variance is $\sigma^2\sum k_{ij}^2$. For this kernel $\sum k_{ij}^2=0.0345$, as if the blur
averaged about 29 equal values, which gives $30\sqrt{0.0345}\approx5.6$. Decimation only drops values, so it doesn't
change σ. Saving the noisy $y$ as 8-bit clips the darkest and brightest values, and σ falls to 29.3.

### What JPEG does to noise

The last three lines compare each image with the clean BD image. JPEG at quality 50 costs some accuracy on its own:
30.67 dB. The noisy $y$ scores 18.78 dB. Saving that noisy $y$ as JPEG raises its score to 22.17 dB, because JPEG drops
much of the fine-grained noise along with the fine detail. It doesn't restore the image. The noise turns into blotches
that follow JPEG's blocks, and they look nothing like the original speckles. The order of the stages changes $y$.

??? question "Noise with a standard deviation of 30 is added to x before a 4 × 4 block average. How large is it in y?"
    Each LR value averages 16 independent noise values with weight 1/16. The variance falls to $30^2/16$, so the
    standard deviation falls to $30/4=7.5$. The Gaussian in `degrade.py` acts like an average of about 29 values,
    which gives 5.6.

??? question "Why can't JPEG be written as a blur kernel k?"
    A kernel applies the same weights at every position, and doubling $x$ doubles $x \ast k$. JPEG rounds each block's
    patterns to fixed steps, and rounding doesn't double when its input doubles. It also works on a fixed 8 × 8 grid,
    so shifting the image changes the result. Neither property holds.

## The degradation as a matrix

Blur and decimation are *linear*: doubling $x$ doubles $y$, and degrading the sum of two images gives the sum of
their degraded versions. Any linear degradation can be written as one matrix $A$ that multiplies the HR pixels, stacked
into a single column:

$$
y = Ax + n.
$$

Take one row of four HR pixels, $x = [x_1, x_2, x_3, x_4]$, and average each pair. This is Lesson 1's block averaging
in one dimension, with $s=2$:

$$
\begin{bmatrix} y_1 \\ y_2 \end{bmatrix}
=
\begin{bmatrix} \tfrac12 & \tfrac12 & 0 & 0 \\ 0 & 0 & \tfrac12 & \tfrac12 \end{bmatrix}
\begin{bmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{bmatrix}.
$$

Each row of $A$ holds the weights of one LR pixel. With $x = [16, 48, 144, 208]$, we get $y = [32, 176]$.

The *adjoint* $A^\top$, the transpose of $A$, uses the same weights in the other direction. It sends each LR value back
to the HR pixels it came from:

$$
A^\top y = \big[\tfrac12 y_1,\ \tfrac12 y_1,\ \tfrac12 y_2,\ \tfrac12 y_2\big] = [16, 16, 88, 88].
$$

For a blur followed by decimation, $A^\top$ means "upsample, then blur": insert zeros between the LR values to get back
to the HR grid, then filter with the kernel flipped.

$A^\top$ is not an inverse. Applying $A$ to $A^\top y$ gives $[16, 88]$, half of $y$, so $AA^\top = \tfrac12 I$, where
$I$ is the identity matrix. Likewise $A^\top A x = [16, 16, 88, 88]$, not $x$. Doubling $A^\top y$ copies each LR value
into both pixels of its pair, $[32, 32, 176, 176]$, and that does average back to $y$.
[Chapter 4](04-inverse-problem.md) shows why it is still only one of many HR images with the same $y$.

<figure class="bb-diagram" markdown="0">
  <div class="bb-diagram__panels" data-search-exclude="true">
--8<-- "assets/diagrams/degradation-matrix-a.svg"
--8<-- "assets/diagrams/degradation-matrix-at.svg"
--8<-- "assets/diagrams/degradation-matrix-aat.svg"
  </div>
  <figcaption>A averages each pair with weights ½: 16 and 48 give 32, and 144 and 208 give 176. A<sup>T</sup> sends each LR value back to both pixels of its pair with the same weight, giving 16, 16, 88, and 88. Averaging those pairs again gives 16 and 88, half of y.</figcaption>
</figure>

For the cat, $x$ has 256 × 256 = 65,536 values per channel and $y$ has 64 × 64 = 4,096, so $A$ has 4,096 rows and
65,536 columns. Stored as 64-bit numbers it would fill about 2.1 GB, although almost every entry is zero: an interior
row of BD has 49 nonzero weights, one for each entry of the 7 × 7 kernel. Code never builds $A$. It applies $A$ and
$A^\top$ as functions, like `blur` and `decimate` in `degrade.py`. The reconstruction methods in
[Chapter 8](../02-classical/08-spatial-reconstruction/index.md) use both.

## Several frames of the same scene

A burst of photos or a video gives several LR images of one scene. Each frame $i$ has its own motion, blur, sampling,
and noise:

$$
y_i = D_i B_i W_i x + n_i.
$$

$W_i$ *warps* the scene, for example by shifting it. $B_i$ blurs it, $D_i$ decimates it, and $n_i$ is the frame's
noise. All three operators are matrices like $A$.

Take eight HR samples $x_1, \dots, x_8$ with $s=2$ and no blur. Frame 1 keeps $x_1, x_3, x_5, x_7$. If the camera moves
by one HR pixel, half an LR pixel, frame 2 keeps $x_2, x_4, x_6, x_8$. Together the two frames hold every HR sample.
With blur, each frame still adds samples of the blurred scene at new positions. Frames without any shift between them
only help average out the noise. [Chapter 7](../02-classical/07-multiframe-reconstruction.md) builds the first
super-resolution methods on this idea.

## Benchmarks and real cameras

| Name | Degradation | Scales in RDN |
| --- | --- | --- |
| BI | bicubic downsampling | ×2, ×3, ×4 |
| BD | 7 × 7 Gaussian blur with σ = 1.6, then downsampling | ×3 |
| DN | bicubic downsampling, then Gaussian noise with σ = 30 | ×3 |

Synthetic degradations like these ask how well a method undoes a degradation that is known in advance. Methods meet
three situations:

- **Known bicubic degradation.** Training and test images both come from BI. Most benchmark tables use it.
- **Known blur and noise.** The kernel $k$ and noise level σ are given or measured, as in BD and DN, and the method
  may use them. This is *non-blind* SR.
- **Unknown degradation.** A real photo went through a camera, and often through several rounds of resizing and
  compression online. Nobody wrote down its $k$ or σ. [Chapter 27](../06-perceptual-real-world/27-blind-sr/index.md)
  covers *blind* SR, which estimates or adapts to the degradation, and
  [Chapter 28](../06-perceptual-real-world/28-real-degradations/index.md) builds training data from realistic ones.

### What a camera adds

A camera's sensor records *RAW* values. They are proportional to the light, with one color per pixel behind the color
filter mosaic from Chapter 2, and their noise grows with the brightness. On RAW data the model stays close to linear:
blur, a mosaic that keeps one color per pixel, and noise. A JPEG from a phone or camera has also been through the
camera's *image signal processor* (ISP):

- **Demosaicing** estimates the two missing colors at every pixel.
- **White balance** scales the color channels so that white surfaces look white.
- **Denoising** smooths the noise, usually more strongly in flat areas than near edges.
- **Sharpening** boosts edges and can add bright and dark halos beside them.
- **Tone mapping** compresses the brightness range and applies the gamma encoding from Chapter 1.
- **JPEG compression** rounds away fine detail in 8 × 8 blocks.

Several of these steps depend on the image content, so the degradation changes from one part of the photo to the next.
It is *nonlinear* and *spatially varying*: no single $k$ and σ describe it.

## Common pitfalls

- **Degradation mismatch.** A model trained only on BI pairs learns to undo bicubic downsampling. On a photo with
  another blur, noise level, or compression it can sharpen the wrong patterns or amplify the noise.
- **Clipping and rounding.** Saving a noisy $y$ as 8-bit clips values below 0 and above 255, so near black and white
  the noise is no longer zero-mean Gaussian. In `degrade.py`, σ drops from 29.9 to 29.3. Keep $y$ in floating point
  when a method assumes Gaussian noise.
- **Sample positions.** Decimation can keep any pixel of each block, and libraries place pixel centers differently.
  If the $A$ in your code samples other positions than the data did, it describes a shifted image, and every
  reconstruction inherits the shift. BD in `degrade.py` keeps offset 2 in each block, half an HR pixel along each axis
  from the block center that BI samples.
- **Different bicubic code.** MATLAB's `imresize`, Pillow, OpenCV, and PyTorch differ in their bicubic kernel,
  antialiasing, and border handling, so their BI images differ. Most published BI results use MATLAB's `imresize`.
  Compare scores only between LR images made the same way.

??? note "Further reading"
    - **Elad and Feuer** (IEEE TIP 1997) — [*Restoration of a single superresolution image from several blurred, noisy, and undersampled measured images*](https://doi.org/10.1109/83.650118):
      the matrix model for several frames, with decimation, blur, and warp operators.
    - **Zhang et al.** (CVPR 2018) — [*Residual Dense Network for Image Super-Resolution*](https://arxiv.org/abs/1802.08797):
      the BI, BD, and DN settings.
    - **Liu et al.** (TPAMI 2022) — [*Blind Image Super-Resolution: A Survey and Beyond*](https://arxiv.org/abs/2107.03055):
      degradation models for blind and real-world SR.

*Photo by Stefan van der Walt (CC0). [Chelsea the cat, scikit-image sample data](https://scikit-image.org/docs/stable/api/skimage.data.html#skimage.data.chelsea).*
{ .bb-prereq }

[**Next** Chapter 4 · The inverse problem and types of super-resolution](04-inverse-problem.md){ .bb-next }
