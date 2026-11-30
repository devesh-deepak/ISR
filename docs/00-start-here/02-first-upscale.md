---
description: "See why nearest-neighbor, bilinear, and bicubic interpolation produce different edges when they upscale the same image."
status: done
needs: Python and Pillow or Google Colab       # shown with the lesson on the home page
time: 20 min
hide:
  - footer
---

# One image, three upscaling methods { #run-your-first-upscale }

Why does one enlargement look blocky and another look blurred? Upscale the same photo with nearest-neighbor,
bilinear, and bicubic interpolation, then see how each method calculates one pixel.
{ .bb-lead }

The notebook runs the examples in your browser and checks the hand calculation.

[:simple-googlecolab: Open notebook in Google Colab](https://colab.research.google.com/github/devesh-deepak/ISR/blob/main/docs/assets/notebooks/lesson-2-first-upscale.ipynb){ .md-button .bb-colab }
[Download the notebook](../assets/notebooks/lesson-2-first-upscale.ipynb){ download="lesson-2-first-upscale.ipynb" }
{ .bb-actions }

## Get the LR input and HR reference { #get-the-two-images }

To run the scripts locally, download both files into a new folder.

- 64 × 64 low-resolution (LR) input $y$. [Download `cat-small.png`](../assets/img/lessons/cat-small.png){ download="cat-small.png" }
- 256 × 256 high-resolution (HR) reference $x$. [Download `cat-original.png`](../assets/img/lessons/cat-original.png){ download="cat-original.png" }

Install Pillow, a Python library for working with images.

```bash
python -m pip install pillow
```

If your computer calls Python `python3`, use `python3` here and in every command below.

## Run the interpolation methods { #run-bicubic-upscaling }

We upsample $y$ by a scale factor of $s=4$. Each method produces its own $256 \times 256$ estimate $\hat{x}$.

Save the script as `upscale.py` in the same folder. [Download `upscale.py`](../assets/code/upscale.py){ download="upscale.py" }

```python title="upscale.py"
--8<-- "assets/code/upscale.py"
```

Run it from that folder.

```bash
python upscale.py
```

The script saves `cat-nearest.png`, `cat-bilinear.png`, and `cat-bicubic.png` in the same folder. It prints each size
as `(width, height)`.

```text
input size:  (64, 64)
output size: (256, 256)
```

## Compare the whiskers

Compare the three outputs with the HR reference. Follow the diagonal edge below the nose and look for thin whiskers.

<figure class="bb-gallery bb-gallery--four" style="--item: 160px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![Nearest-neighbor output with stair-step edges below the nose](../assets/img/lessons/cat-whiskers-nearest.png){ width="160" height="160" }<span class="bb-gallery__label">Nearest neighbor</span></div>
<div class="bb-gallery__item" markdown="span">![Bilinear output with blurred edges](../assets/img/lessons/cat-whiskers-bilinear.png){ width="160" height="160" }<span class="bb-gallery__label">Bilinear</span></div>
<div class="bb-gallery__item" markdown="span">![Bicubic output with a sharper edge below the nose](../assets/img/lessons/cat-whiskers-bicubic.png){ width="160" height="160" }<span class="bb-gallery__label">Bicubic</span></div>
<div class="bb-gallery__item" markdown="span">![HR reference with distinct white whiskers](../assets/img/lessons/cat-whiskers-original.png){ width="160" height="160" }<span class="bb-gallery__label">HR reference</span></div>
</div>
<figcaption>Matching 80 × 80 crops shown at the same magnification. Open the full images for <a href="../../assets/img/lessons/cat-nearest.png">nearest neighbor</a>, <a href="../../assets/img/lessons/cat-bilinear.png">bilinear</a>, <a href="../../assets/img/lessons/cat-bicubic.png">bicubic</a>, or the <a href="../../assets/img/lessons/cat-original.png">HR reference</a>.</figcaption>
</figure>

Nearest neighbor leaves visible stair steps along the diagonal. Bilinear spreads the transition across more pixels,
which softens the edge. Bicubic preserves more contrast along this edge. The finest whiskers are distinct in the HR
reference and faint in all three outputs.

## How interpolation fills the larger grid { #how-bicubic-picks-each-new-pixel }

*Upsampling* puts more pixels across the same image. We write it as $\hat{x}=y\uparrow_s$. To choose a value for
a pixel in $\hat{x}$, first find where its center falls on the LR grid $y$. If it lands between input pixel centers,
*interpolation* estimates the value from nearby input pixels.

For a simple example, use $s=2$. Two output pixels fit across the width of each input pixel. Their centers land
a quarter of an input pixel to either side of its center. Let's calculate one of those values.

### Start with two pixels in one row

Take two adjacent grayscale pixels with values 16 and 144. Label their centers as columns 0 and 1, one input
pixel apart. Suppose we need the value at column 0.25, one quarter of an input pixel to the right of column 0.
Copying the nearer pixel gives 16. Blending the two according to distance gives $\tfrac34(16)+\tfrac14(144)=48$.

### Add a second direction

A pixel in an image has a row as well as a column. Use the same column 0.25 and place the target at row 0.25, so
it sits a quarter of the way between rows 0 and 1. Row 0 contains the two pixels we just used. Row 1 has 80 and
208 in the same columns. The labels −1 and 2 mark the next neighbors around this interior patch.

```text
column  -1    0    1    2
row -1  16   16  144  144
row  0  16   16  144  144
row  1  80   80  208  208
row  2  80   80  208  208
```

The calculations use one grayscale value per pixel. On an RGB image, the same rule is applied to each channel.
In the diagrams, a *weight* multiplies a pixel value before it contributes to the result. The rule that assigns
weights based on position is called the *interpolation kernel*.

### Nearest neighbor copies one pixel

Pick the closest row and column in $y$. Both target coordinates are 0.25, so the closest center is at row 0,
column 0. Copy its value **16** into $\hat{x}$. The selected pixel changes when you cross a midpoint between
centers. At $s=4$, each input pixel becomes a 4 × 4 block of copies, so diagonal edges look like stairs.

<figure class="bb-diagram" markdown="0">
  <div class="bb-diagram__panels" data-search-exclude="true">
--8<-- "assets/diagrams/nearest-closest.svg"
--8<-- "assets/diagrams/nearest-weights.svg"
--8<-- "assets/diagrams/nearest-row.svg"
  </div>
  <figcaption>The target is closest to the pixel with value 16. That pixel gets weight 1 and all others get weight 0. The profile along row 0 jumps from 16 to 144 halfway between the input centers.</figcaption>
</figure>

### Bilinear blends four pixels in two steps

Bilinear interpolation extends the one-row blend to two directions. Along either direction, if the target is a
fraction $t$ of the way from the pixel with value $a$ to the pixel with value $b$, use $(1-t)a+tb$. Moving closer
to $b$ gives it more weight. Use $t=1/4$ across each row and then again between the rows.

1. Blend columns 0 and 1 in each row. Row 0 gives 48, as before. Row 1 gives
   $\tfrac34(80)+\tfrac14(208)=112$.
2. Blend 48 and 112 in the vertical direction. The target is closer to row 0, so
   $\tfrac34(48)+\tfrac14(112)=64$.

The result is **64**. *Bilinear* means linear along each axis. Along a row, an abrupt change between input samples
becomes a ramp, so the upsampled edge looks softer.

<figure class="bb-diagram" markdown="0">
  <div class="bb-diagram__panels" data-search-exclude="true">
--8<-- "assets/diagrams/bilinear-blend.svg"
--8<-- "assets/diagrams/bilinear-weights.svg"
--8<-- "assets/diagrams/bilinear-row.svg"
  </div>
  <figcaption>Horizontal interpolation gives 48 and 112. Vertical interpolation of those values gives 64 at the target. The kernel weight falls linearly to zero one pixel away, and the profile along row 0 joins 16 and 144 with a straight ramp.</figcaption>
</figure>

### Bicubic blends up to sixteen pixels with curved weights

Bicubic interpolation also works horizontally and then vertically. In a row, it uses the two pixels that
surround the target and one extra pixel on each side. Those extra values help shape a curved transition through
the middle pair. Using four values along each axis gives a 4 × 4 neighborhood.

Pillow gets the weights from a *cubic convolution kernel*, a curve made from third-degree polynomials. At the
quarter-pixel target, the middle pair gets positive weights and the outer pair gets small negative weights.
From left to right, or top to bottom in the second pass, the weights are

$$
\frac{1}{128}(-9,\ 111,\ 29,\ -3).
$$

1. Multiply each pixel by its weight and add the four terms. In row 0, the first two pixels both have value 16,
   so combine their weights as $(-9+111)/128=102/128$. The last two both have value 144, with combined weight
   $(29-3)/128=26/128$. The row result is $\tfrac{102}{128}(16)+\tfrac{26}{128}(144)=42$.
   Row −1 also gives 42. Rows 1 and 2 each give 106 using 80 and 208.
2. Apply the same weights vertically because the vertical offset is also a quarter pixel. The values 42, 42,
   106, and 106 give $\tfrac{102}{128}(42)+\tfrac{26}{128}(106)=55$.

The result is **55**. At this target on the dark side of the edge, the bicubic value is closer to the dark input
levels than the bilinear value of 64. Negative weights can also push values below or above the nearby range. The
resulting dark or bright bands near an edge are called *ringing*. The weights sum to one, so a constant region
keeps its original value.

<figure class="bb-diagram" markdown="0">
  <div class="bb-diagram__panels" data-search-exclude="true">
--8<-- "assets/diagrams/bicubic-passes.svg"
--8<-- "assets/diagrams/bicubic-weights.svg"
--8<-- "assets/diagrams/bicubic-row.svg"
  </div>
  <figcaption>The four horizontal results feed the vertical pass. The kernel gives negative weights to samples between one and two pixels away. Along row 0, extend the left side at 16 and the right side at 144. The profile undershoots to 8 at column −0.5 and overshoots to 152 at column 1.5.</figcaption>
</figure>

??? question "Why are fine whiskers still hard to see after interpolation?"
    Downsampling combined thin whiskers with the surrounding fur. A faint change in the LR pixels can come from
    a thin bright line, a wider dim line, or a gradual change in the fur. All three methods use those same LR
    values, so the shape of the original detail remains ambiguous.

## Resize settings that affect the result { #common-pitfalls }

- **Library settings.** Bicubic results depend on the kernel, the coordinate mapping, and how the implementation
  handles image boundaries. Use Pillow to reproduce these examples. See
  [Chapter 5.2 · Bicubic](../02-classical/05-interpolation/02-bicubic.md).
- **Antialiasing.** When downsampling with bicubic, Pillow uses a wider filter to suppress fine patterns that could
  otherwise appear as false, coarser patterns (*aliasing*). The LR cat input was generated with
  `original.resize((64, 64), Image.Resampling.BICUBIC)`. See
  [Chapter 2 · Sampling, aliasing, and blur](../01-image-formation/02-sampling-aliasing-blur.md).

??? note "Further reading"
    - [Chapter 5 · Interpolation](../02-classical/05-interpolation/index.md) goes deeper into the math behind these methods.
    - Keys derives the cubic convolution weights in [*Cubic convolution interpolation for digital image processing*](https://doi.org/10.1109/TASSP.1981.1163711).
    - Pillow describes the filters used in this lesson in its [filter documentation](https://pillow.readthedocs.io/en/stable/handbook/concepts.html#filters).

[**Next** Lesson 3 · Compare upscaling methods with PSNR](03-measure-psnr.md){ .bb-next }
