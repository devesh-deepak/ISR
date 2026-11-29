---
description: "Upsample an image with nearest-neighbor, bilinear, and bicubic interpolation, then calculate a pixel by hand."
status: done
needs: Python and Pillow or Google Colab       # shown with the lesson on the home page
time: 20 min
hide:
  - footer
---

# Run your first upscale

Use nearest-neighbor, bilinear, and bicubic interpolation to upsample a 64 × 64 image to 256 × 256. Compare the same
crop in each output, then calculate one pixel by hand to see how the three methods use their neighbors.
{ .bb-lead }

The Google Colab notebook runs the Python examples and checks the worked pixel calculation in your browser.

[:simple-googlecolab: Open in Colab](https://colab.research.google.com/github/devesh-deepak/ISR/blob/main/docs/assets/notebooks/lesson-2-first-upscale.ipynb){ .md-button }
[Download the notebook](../assets/notebooks/lesson-2-first-upscale.ipynb){ download="lesson-2-first-upscale.ipynb" }
{ .bb-actions }

## Get the LR input and HR reference { #get-the-two-images }

Download both into a new folder.

- 64 × 64 low-resolution (LR) input. [Download `cat-small.png`](../assets/img/lessons/cat-small.png){ download="cat-small.png" }
- 256 × 256 original, used as the high-resolution (HR) reference. [Download `cat-original.png`](../assets/img/lessons/cat-original.png){ download="cat-original.png" }

Install Pillow, a Python library for working with images.

```bash
python -m pip install pillow
```

If your computer calls Python `python3`, use `python3` here and in every command below.

## Run the interpolation methods { #run-bicubic-upscaling }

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

## How interpolation estimates each pixel { #how-bicubic-picks-each-new-pixel }

Place the LR pixel centers at integer row and column coordinates. Map each output pixel center onto that grid.
It can land at a fractional position, where interpolation estimates a value from nearby input pixels. For an RGB
image, apply the same weights separately to each channel.

Use the target at column 0.25 and row 0.25 on this grayscale grid. It is one quarter of the way from 0 to 1 along
each axis. The four samples around it are 16 and 144 in row 0, and 80 and 208 in row 1.

```text
column  -1    0    1    2
row -1  16   16  144  144
row  0  16   16  144  144
row  1  80   80  208  208
row  2  80   80  208  208
```

For each method, the diagrams show the calculation at the target, the *interpolation kernel* (the weight as a
function of the offset along one axis), and the interpolated values along row 0.

### Nearest neighbor copies one pixel

Round each target coordinate to the nearest input row or column. Both round to 0, so copy the value **16**. The
selected pixel changes at the midpoint between adjacent input centers. At ×4, each input pixel becomes a 4 × 4
block of copies, so diagonal edges look like stairs.

<figure class="bb-diagram" markdown="0">
  <div class="bb-diagram__panels" data-search-exclude="true">
--8<-- "assets/diagrams/nearest-closest.svg"
--8<-- "assets/diagrams/nearest-weights.svg"
--8<-- "assets/diagrams/nearest-row.svg"
  </div>
  <figcaption>The target is closest to the pixel with value 16. That pixel gets weight 1 and all others get weight 0. The profile along row 0 jumps from 16 to 144 halfway between the input centers.</figcaption>
</figure>

### Bilinear blends four pixels in two steps

Let $a$ and $b$ be two pixel values on a line. If the target is a fraction $t$ of the way from the first pixel
center to the second, the interpolated value is $(1-t)a + tb$. At $t=1/4$, the nearer sample gets weight $3/4$
and the farther sample gets $1/4$.

1. Blend horizontally in the two neighboring rows. The upper row gives $0.75(16)+0.25(144)=48$. The lower row
   gives $0.75(80)+0.25(208)=112$.
2. Blend those two results vertically. The target is closer to the upper row, so $0.75(48)+0.25(112)=64$.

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

Bicubic also interpolates horizontally and then vertically, using four samples along each axis. Pillow uses a
*cubic convolution kernel*, a weight curve built from polynomials with powers up to three. At our quarter-pixel
offset, the two samples that bracket the target get positive weights and the two outer samples get small negative
weights. In order from left to right or top to bottom, the weights are

$$
\frac{1}{128}(-9,\ 111,\ 29,\ -3).
$$

1. Compute a weighted sum across each row. The first two weights add to $102/128$ and the last two add to
   $26/128$. In each of the top two rows this gives $(102/128)(16) + (26/128)(144) = 42$. The bottom two rows
   each give 106 by the same calculation with 80 and 208.
2. Apply the same weights vertically because the vertical offset is also a quarter pixel. The values 42, 42,
   106, and 106 give $(102/128)(42) + (26/128)(106) = 55$.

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
  [Chapter 2 · Sampling, aliasing & blur](../01-image-formation/02-sampling-aliasing-blur.md).

??? note "Further reading"
    - [Chapter 5 · Interpolation](../02-classical/05-interpolation/index.md) goes deeper into the math behind these methods.
    - Keys derives the cubic convolution weights in [*Cubic convolution interpolation for digital image processing*](https://doi.org/10.1109/TASSP.1981.1163711).
    - Pillow describes the filters used in this lesson in its [filter documentation](https://pillow.readthedocs.io/en/stable/handbook/concepts.html#filters).

[**Next** Lesson 3 · Measure it with PSNR](03-measure-psnr.md){ .bb-next }
