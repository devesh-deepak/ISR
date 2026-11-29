---
description: "Enlarge a small image with nearest-neighbor, bilinear, and bicubic interpolation, and calculate a pixel by hand."
status: done
needs: Python and Pillow       # shown with the lesson on the home page
time: 20 min
hide:
  - footer
---

# Run your first upscale

You will enlarge a 64 × 64 image to 256 × 256 using nearest-neighbor, bilinear, and bicubic interpolation. The three
methods use the same input pixels and differ in how they choose each new value.
{ .bb-lead }

No Python on your computer? The lesson's notebook runs every step in Google Colab, including the hand calculation.

[:simple-googlecolab: Open in Colab](https://colab.research.google.com/github/devesh-deepak/ISR/blob/main/docs/assets/notebooks/lesson-2-first-upscale.ipynb){ .md-button }
[Download the notebook](../assets/notebooks/lesson-2-first-upscale.ipynb){ download="lesson-2-first-upscale.ipynb" }
{ .bb-actions }

## Get the two images

Download both into a new folder.

- [cat-small.png](../assets/img/lessons/cat-small.png){ download="cat-small.png" } — the 64 × 64 input
- [cat-original.png](../assets/img/lessons/cat-original.png){ download="cat-original.png" } — the 256 × 256
  original, for comparison

Install Pillow, a Python library for working with images.

```bash
python -m pip install pillow
```

If your computer calls Python `python3`, use `python3` here and in every command below.

## Run the three upscales { #run-bicubic-upscaling }

Save the script as `upscale.py` in the same folder. [Download `upscale.py`](../assets/code/upscale.py){ download="upscale.py" }

```python title="upscale.py"
--8<-- "assets/code/upscale.py"
```

Run it from that folder.

```bash
python upscale.py
```

It saves `cat-nearest.png`, `cat-bilinear.png`, and `cat-bicubic.png` next to the originals. It prints the input and
output dimensions, in width and height.

```text
input size:  (64, 64)
output size: (256, 256)
```

## Compare the whiskers

Compare the same region in the three enlargements and the original. Follow the diagonal edge below the nose, then
look for the fine white whiskers.

<figure class="bb-gallery bb-gallery--four" style="--item: 160px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![Nearest-neighbor enlargement with blocky edges below the nose](../assets/img/lessons/cat-whiskers-nearest.png){ width="160" height="160" }<span class="bb-gallery__label">Nearest neighbor</span></div>
<div class="bb-gallery__item" markdown="span">![Bilinear enlargement with softly blended edges](../assets/img/lessons/cat-whiskers-bilinear.png){ width="160" height="160" }<span class="bb-gallery__label">Bilinear</span></div>
<div class="bb-gallery__item" markdown="span">![Bicubic enlargement with slightly more defined edges](../assets/img/lessons/cat-whiskers-bicubic.png){ width="160" height="160" }<span class="bb-gallery__label">Bicubic</span></div>
<div class="bb-gallery__item" markdown="span">![Original crop with sharp white whiskers](../assets/img/lessons/cat-whiskers-original.png){ width="160" height="160" }<span class="bb-gallery__label">Original</span></div>
</div>
<figcaption>The same 80 × 80 region of each 256 × 256 image. Open the full images for <a href="../../assets/img/lessons/cat-nearest.png">nearest neighbor</a>, <a href="../../assets/img/lessons/cat-bilinear.png">bilinear</a>, <a href="../../assets/img/lessons/cat-bicubic.png">bicubic</a>, or the <a href="../../assets/img/lessons/cat-original.png">original</a>.</figcaption>
</figure>

Nearest neighbor repeats pixel values in blocks, leaving visible steps along the edge. Bilinear smooths those steps
into a softer transition. Bicubic keeps a little more contrast around the edge. The fine whiskers are clearest in
the original, where each one occupies its own set of pixels.

## How each method picks a new pixel { #how-bicubic-picks-each-new-pixel }

To fill the larger grid, first map each output pixel center to a position on the small image. The mapped position
usually falls between input pixel centers. Interpolation estimates the brightness at that position. For an RGB
image, apply the same rule to red, green, and blue separately.

Try one position by hand on this grayscale grid. The target is one quarter of the way from column 0 to column 1
and one quarter of the way from row 0 to row 1. The four samples around it are 16 and 144 above, and 80 and 208 below.

```text
column  -1    0    1    2
row -1  16   16  144  144
row  0  16   16  144  144
row  1  80   80  208  208
row  2  80   80  208  208
```

Each method below comes with three drawings of this example: how the method computes the target, how much weight it
gives a pixel at each distance, and the brightness it draws along row 0.

### Nearest neighbor copies one pixel

Pick the closest row and column and copy their pixel value. Here both round to 0, so the result is **16**. When
the target crosses halfway to the next input pixel, the value jumps. At ×4, copies of each original pixel form a
4 × 4 block, which makes a slanted edge look like stairs.

<figure class="bb-diagram" markdown="0">
  <div class="bb-diagram__panels" data-search-exclude="true">
--8<-- "assets/diagrams/nearest-closest.svg"
--8<-- "assets/diagrams/nearest-weights.svg"
--8<-- "assets/diagrams/nearest-row.svg"
  </div>
  <figcaption><strong>Copy the closest pixel:</strong> the target lies in the region of the pixel 16, so it becomes 16. <strong>Weight by distance:</strong> the closest pixel gets all the weight and every other pixel none. <strong>Along row 0:</strong> the copies form flat steps that jump halfway between pixels.</figcaption>
</figure>

### Bilinear blends four pixels in two steps

On a line, a fraction $t$ of the way from value $a$ to value $b$ gives $(1-t)a + tb$. At $t=1/4$, the closer
value gets three quarters of the weight and the farther value gets one quarter.

1. Blend horizontally in the two neighboring rows. The upper row gives $0.75(16)+0.25(144)=48$. The lower row
   gives $0.75(80)+0.25(208)=112$.
2. Blend those two results vertically. The target is closer to the upper row, so $0.75(48)+0.25(112)=64$.

The result is **64**. The name *bilinear* describes the two straight-line blends, one along each axis. The gradual
blend softens an abrupt change in brightness.

<figure class="bb-diagram" markdown="0">
  <div class="bb-diagram__panels" data-search-exclude="true">
--8<-- "assets/diagrams/bilinear-blend.svg"
--8<-- "assets/diagrams/bilinear-weights.svg"
--8<-- "assets/diagrams/bilinear-row.svg"
  </div>
  <figcaption><strong>Blend rows, then columns:</strong> step 1 gives 48 and 112, a quarter of the way along each row; step 2 gives 64, a quarter of the way down. <strong>Weight by distance:</strong> the weight falls in a straight line, so the nearer pixel gets ¾ and the farther one ¼. <strong>Along row 0:</strong> a straight ramp joins neighboring pixels, which softens the edge.</figcaption>
</figure>

### Bicubic blends up to sixteen pixels with curved weights

Bicubic also works across rows and then down columns, using four samples in each pass. To get a sample's weight,
Pillow measures how far it is from the target and puts that distance into a weight curve. Each piece of the curve
uses powers up to the third power, which makes it *cubic*. The two inner samples get positive weights, and the
two outer ones get small negative weights. At a quarter of the way between the inner samples, the weights from
left to right, or top to bottom, are

$$
\frac{1}{128}(-9,\ 111,\ 29,\ -3).
$$

1. Blend horizontally across all four rows. In the first two rows, the pair of 16s gets a combined weight of
   $102/128$ and the pair of 144s gets $26/128$, giving 42. Doing the same with 80 and 208 gives 106 in the last
   two rows.
2. Blend vertically with the same weights, since the vertical offset is also a quarter. The result is
   $(102/128)(42)+(26/128)(106)=55$.

The result is **55**. On this darker side of the step, the cubic blend stays darker than bilinear's 64. That helps
keep the edge crisp. Near a strong edge, the negative weights can also push a value outside the nearby brightness
range, creating a light or dark halo. The weights sum to one, so a flat patch keeps its original brightness.

<figure class="bb-diagram" markdown="0">
  <div class="bb-diagram__panels" data-search-exclude="true">
--8<-- "assets/diagrams/bicubic-passes.svg"
--8<-- "assets/diagrams/bicubic-weights.svg"
--8<-- "assets/diagrams/bicubic-row.svg"
  </div>
  <figcaption><strong>Two passes over 16 pixels:</strong> pass 1 blends each row with the column weights at the top, and pass 2 blends the four results with the row weights at the left, all in 128ths. <strong>Weight by distance:</strong> a smooth curve that dips below zero between one and two pixels away. <strong>Along row 0</strong>, continued with 16 to the left and 144 to the right: an S-shaped curve, steeper than bilinear's ramp, that dips to 8 before the edge and rises to 152 after it. That dip and rise are the halos.</figcaption>
</figure>

??? question "Why are fine whiskers still hard to see after interpolation?"
    Shrinking mixed the brightness of thin whiskers with the fur around them. All three methods use those same
    mixed values. A soft change in the input can come from a thin line, a wider faint line, or a gradual change in
    the fur, and each would call for a different set of output pixels.

## Common pitfalls

- **Resize implementations vary.** The output depends on the exact cubic weights, how pixel centers are mapped, and
  how the library handles the image border. Use Pillow to reproduce the scores in these lessons. See
  [Chapter 5.2 · Bicubic](../02-classical/05-interpolation/02-bicubic.md) for more on these choices.
- **Shrinking uses a wider filter.** Pillow takes more input pixels into account per output pixel when shrinking
  with bicubic. This smooths fine patterns to reduce false patterns, a distortion called *aliasing*. The small cat
  was made with `original.resize((64, 64), Image.Resampling.BICUBIC)`. See
  [Chapter 2 · Sampling, aliasing & blur](../01-image-formation/02-sampling-aliasing-blur.md).

??? note "Further reading"
    - [Chapter 5 · Interpolation](../02-classical/05-interpolation/index.md) goes deeper into the math behind these methods.
    - Keys derives the cubic convolution weights in [*Cubic convolution interpolation for digital image processing*](https://doi.org/10.1109/TASSP.1981.1163711).
    - Pillow describes the filters used in this lesson in its [filter documentation](https://pillow.readthedocs.io/en/stable/handbook/concepts.html#filters).

[**Next** Lesson 3 · Measure it with PSNR](03-measure-psnr.md){ .bb-next }
