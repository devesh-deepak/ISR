---
description: "Learn what a digital image stores and what resolution measures, from pixels and color to gamma and pixel coordinates."
status: done
hide:
  - footer
---

# Images as sampled signals

What does a digital image store, and what does resolution measure? Read the cat photo as an array of numbers, then
see how color, bit depth, gamma, and pixel positions change what those numbers mean.
{ .bb-lead }

## Read the cat as numbers

Download the HR reference from the lessons into a new folder.

- 256 × 256 RGB photo. [Download `cat-original.png`](../assets/img/lessons/cat-original.png){ download="cat-original.png" }

Install NumPy and Pillow if you don't have them yet.

```bash
python -m pip install numpy pillow
```

Save the script as `cat_numbers.py` and run `python cat_numbers.py` in the same folder.
[Download `cat_numbers.py`](../assets/code/cat_numbers.py){ download="cat_numbers.py" }

```python title="cat_numbers.py"
--8<-- "assets/code/cat_numbers.py"
```

```text
size: (256, 256)
shape: (256, 256, 3) uint8
range: 0 to 231
nose pixel: [127  51  25]
nose Y'CbCr: [ 71 102 168]
round trip, max error: 1
values changed: 0.16%
```

Pillow reports the size as (width, height). NumPy stores the same pixels in an array of shape (rows, columns,
channels): 256 rows, 256 columns, and three *channels* for red, green, and blue. Each entry is an 8-bit unsigned
integer (`uint8`), so it takes one of $2^8=256$ levels, from 0 (no light in that channel) to 255. The cat uses
levels 0 to 231. The nose pixel at row 190, column 150 has much more red than green or blue, so it looks reddish
brown.

A camera sees light that varies continuously across the scene, but the file keeps one number per channel at each
position of a grid. Each number is a *sample* of the scene, rounded to the nearest of the 256 levels. That rounding
is called *quantization*. A digital image is a *sampled signal*: a continuous pattern of light recorded only on a
grid. [Chapter 2](02-sampling-aliasing-blur.md) shows what the grid can miss. The last three lines of the output
convert the colors; the section on [luma and chroma](#split-the-color-into-luma-and-chroma) explains them.

### Keep track of the axis order

Libraries order the axes differently. Follow a photo that is 128 pixels wide and 96 pixels tall through an upscale
at $s=4$:

| Where | Axis order | LR input | ×4 output |
| --- | --- | --- | --- |
| Pillow `size` | width, height | (128, 96) | (512, 384) |
| NumPy `shape` | rows, columns, channels | (96, 128, 3) | (384, 512, 3) |
| PyTorch tensor | batch, channels, rows, columns | (1, 3, 96, 128) | (1, 3, 384, 512) |

Deep-learning code stacks images into a *tensor* of shape $B \times C \times H \times W$: batch size, channels,
height, and width. In every order, the ×4 output holds $s^2=16$ times as many values: 589,824 instead of 36,864.

??? question "A 4K frame is 3840 × 2160 pixels. What is its NumPy shape in RGB, and how many 8-bit values does it hold?"
    Rows come first, so the shape is (2160, 3840, 3). It holds 2160 × 3840 × 3 = 24,883,200 values, about 24.9 MB
    before compression.

## Split the color into luma and chroma

Many SR methods and papers replace red, green, and blue with *luma* $Y'$, a weighted sum of the three that follows
perceived brightness, and two *chroma* channels, $C_b$ and $C_r$, that record color. The first row of `M` in the
script holds the luma weights from the BT.601 standard:

$$
Y' = 0.299R' + 0.587G' + 0.114B'.
$$

Green gets the largest weight because our eyes are most sensitive to it. $C_b$ measures how much bluer a pixel is
than its luma, and $C_r$ how much redder. Both equal 128 for a gray pixel:

$$
C_b = 128 + 0.564\,(B' - Y'), \qquad C_r = 128 + 0.713\,(R' - Y').
$$

The primes mark gamma-encoded values, explained [below](#average-light). For the nose pixel,
$Y' = 0.299(127) + 0.587(51) + 0.114(25) \approx 70.8$, stored as 71. Its $C_r$ of 168 lies well above 128 because
the nose is red.

<figure class="bb-gallery bb-gallery--three" style="--item: 256px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![Luma of the cat with sharp whiskers, fur, and eyes](../assets/img/image-formation/signals-ycc-luma.png){ width="256" height="256" }<span class="bb-gallery__label">Luma Y′</span></div>
<div class="bb-gallery__item" markdown="span">![Blue-difference chroma with smooth patches, the eyes, and faint whiskers](../assets/img/image-formation/signals-ycc-cb.png){ width="256" height="256" }<span class="bb-gallery__label">Chroma Cb</span></div>
<div class="bb-gallery__item" markdown="span">![Red-difference chroma, mostly smooth, with a bright nose](../assets/img/image-formation/signals-ycc-cr.png){ width="256" height="256" }<span class="bb-gallery__label">Chroma Cr</span></div>
</div>
<figcaption>The cat split into luma and chroma. The whiskers and fur texture are sharp in Y′. In Cb and Cr, shown with their contrast around 128 tripled, the fur is smooth and the whiskers are faint.</figcaption>
</figure>

Across the cat, neighboring pixels differ by 7.4 levels on average in $Y'$, but by 1.2 in $C_b$ and 0.9 in $C_r$.
Fine detail lives mostly in luma. Several SR methods therefore enlarge only $Y'$ and upsample the chroma channels
with bicubic interpolation, and SR papers often report PSNR on $Y'$ alone.
[Chapter 6](../02-classical/06-first-metrics.md) gives the exact benchmark convention.

The conversion is a change of coordinates with a 3 × 3 matrix. `M` has an inverse, so converting back returns the
original values up to floating-point error, below $10^{-13}$ here. A file stores $Y'$, $C_b$, and $C_r$ as 8-bit
integers, so the script rounds them first. After that rounding, converting back changes 0.16% of the cat's values,
each by one level. Pillow's `convert("YCbCr")` uses the same weights, and so does `convert("L")`, which keeps only
luma.

## Pixel count is not sharpness

In [Lesson 2](../00-start-here/02-first-upscale.md) we upsampled the 64 × 64 cat to 256 × 256 pixels. Each output
has as many pixels as the HR reference, but not as much detail.

<figure class="bb-gallery bb-gallery--three" style="--item: 160px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![Nearest-neighbor output with blocky whiskers](../assets/img/lessons/cat-whiskers-nearest.png){ width="160" height="160" }<span class="bb-gallery__label">Nearest neighbor ×4</span></div>
<div class="bb-gallery__item" markdown="span">![Bicubic output with faint, blurred whiskers](../assets/img/lessons/cat-whiskers-bicubic.png){ width="160" height="160" }<span class="bb-gallery__label">Bicubic ×4</span></div>
<div class="bb-gallery__item" markdown="span">![HR reference with distinct white whiskers](../assets/img/lessons/cat-whiskers-original.png){ width="160" height="160" }<span class="bb-gallery__label">HR reference</span></div>
</div>
<figcaption>Matching 80 × 80 crops of three 256 × 256 images, shown at twice their size. Only the HR reference shows separate whiskers.</figcaption>
</figure>

The pixel count says how densely an image is sampled: its *spatial resolution* in the everyday sense. The finest
detail the image actually shows, its *resolved detail*, depends on how the values were made. Upsampling raises the
pixel count without adding resolved detail. Super-resolution tries to raise both.

### Bit depth sets the number of levels

*Intensity resolution* is the number of levels each sample can take. A channel with $b$ bits has $2^b$ levels, so
256 at 8 bits. With fewer levels, smooth areas break into visible bands.

<figure class="bb-gallery bb-gallery--three" style="--item: 160px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![Whiskers over smooth fur with 256 levels per channel](../assets/img/image-formation/signals-levels-256.png){ width="160" height="160" }<span class="bb-gallery__label">256 levels (8 bits)</span></div>
<div class="bb-gallery__item" markdown="span">![The same crop with 16 levels: bands in the smooth fur](../assets/img/image-formation/signals-levels-16.png){ width="160" height="160" }<span class="bb-gallery__label">16 levels (4 bits)</span></div>
<div class="bb-gallery__item" markdown="span">![The same crop with 4 levels: flat patches of false color](../assets/img/image-formation/signals-levels-4.png){ width="160" height="160" }<span class="bb-gallery__label">4 levels (2 bits)</span></div>
</div>
<figcaption>An 80 × 80 crop from the bottom left of the cat, shown at twice its size, with each channel rounded to evenly spaced levels. At 16 levels the whiskers survive, but the smooth fur breaks into bands. At 4 levels the colors break apart.</figcaption>
</figure>

SR benchmarks store 8 bits per channel. Camera raw files usually keep 12 or 14 bits, and HDR video uses 10 or 12.

??? question "How many levels does a 10-bit channel have, and how far apart are they on a 0 to 1 scale?"
    $2^{10}=1024$ levels, spaced $1/1023 \approx 0.001$ apart. At 8 bits the spacing is $1/255 \approx 0.004$.

## Average light, not stored values { #average-light }

Shrinking an image averages neighboring values. The stored values aren't proportional to light, though. Most image
files use the *sRGB* encoding, which spends more of the 256 levels on dark tones, because our eyes are more
sensitive to small changes there. To get *linear light* $L$, a number from 0 to 1 that is proportional to the light
a display emits, divide the stored value by 255 to get $V$, then decode it:

$$
L = \begin{cases} V / 12.92, & V \le 0.04045,\\[2pt] \left(\dfrac{V + 0.055}{1.055}\right)^{2.4}, & V > 0.04045. \end{cases}
$$

Encoding reverses this: $V = 12.92L$ for $L \le 0.0031308$, and $V = 1.055L^{1/2.4} - 0.055$ above. The curve
is called the *gamma* of sRGB.

Average a black pixel (0) and a white pixel (255). The stored values average to 127.5, which rounds to 128. In
linear light the two pixels give 0 and 1, so their average is 0.5, which encodes to $V = 0.7354$, a stored value of
188. A stored 128 gives only 21.6% of white's light, so averaging stored values darkens fine bright detail on a dark
background.

<figure class="bb-gallery bb-gallery--three" style="--item: 160px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![Alternating black and white columns, each one pixel wide](../assets/img/image-formation/signals-stripes.png){ .no-lightbox width="160" height="160" }<span class="bb-gallery__label">Stripes of 0 and 255</span></div>
<div class="bb-gallery__item" markdown="span">![Uniform gray of value 128](../assets/img/image-formation/signals-gray-128.png){ .no-lightbox width="160" height="160" }<span class="bb-gallery__label">128: stored values averaged</span></div>
<div class="bb-gallery__item" markdown="span">![Uniform gray of value 188](../assets/img/image-formation/signals-gray-188.png){ .no-lightbox width="160" height="160" }<span class="bb-gallery__label">188: light averaged</span></div>
</div>
<figcaption>The tiles are shown at their original size, 160 × 160 pixels. Step back or squint until the stripes blur together. On a typical display they match the 188 tile more closely than the 128 tile.</figcaption>
</figure>

Save and run `linear_light.py`. It shrinks a 4 × 4 stripe pattern by 2 with Pillow's box filter, which averages
stored values, and again in linear light. Then it shrinks the cat by 4 both ways.
[Download `linear_light.py`](../assets/code/linear_light.py){ download="linear_light.py" }

```python title="linear_light.py"
--8<-- "assets/code/linear_light.py"
```

```text
stripes, stored values: 128
stripes, linear light:  188
cat, largest difference: 16
cat, mean difference: 0.65
```

The stripes give 128 and 188, as calculated. On the cat, the two 64 × 64 results differ by up to 16 levels at
high-contrast edges, such as the upper rim of the eye on the left, and by 0.65 levels on average.

Image libraries resize the numbers they are given, so Pillow, OpenCV, and PyTorch average stored values unless you
convert to linear light first. SR benchmarks were made that way. This course also resamples stored sRGB values
unless a page says otherwise, including the degradation models in [Chapter 3](03-degradation-model.md).

## Find the pixel centers

A resize also needs a rule for where each output pixel sits on the input grid. Treat each pixel as a small square
with its value at the center. Number the input centers $u = 0, 1, 2, \ldots$, so an image $W$ pixels wide covers
$-0.5 \le u \le W - 0.5$. If the output pixels at scale factor $s$ cover the same area, output pixel $i$ has its
center at

$$
u = \frac{i + 0.5}{s} - 0.5.
$$

At $s=2$, the first four output centers land at $u = -0.25$, 0.25, 0.75, and 1.25, a quarter of an input pixel to
either side of each input center, as in Lesson 2. This is the *half-pixel* convention. Pillow uses it, and so does
PyTorch's `interpolate` with `align_corners=False`.

<figure class="bb-diagram" markdown="0">
  <div class="bb-diagram__panels" data-search-exclude="true">
--8<-- "assets/diagrams/signals-centers-half.svg"
--8<-- "assets/diagrams/signals-centers-corners.svg"
--8<-- "assets/diagrams/signals-centers-shifted.svg"
  </div>
  <figcaption>Two input pixels, 0 and 255, upsampled to four with bilinear interpolation. With half-pixel centers, the output pixels cover exactly the input's area. Aligning the corner centers squeezes the four samples inward. Sampling output pixel i at u = i/s moves every sample a quarter of an input pixel to the right, so the edge lands half an output pixel early.</figcaption>
</figure>

Save and run `pixel_centers.py`. It upsamples the two-pixel image with Pillow, then computes the bilinear result
for each rule: it blends 0 and 255 by position and repeats the edge values beyond the outer centers.
[Download `pixel_centers.py`](../assets/code/pixel_centers.py){ download="pixel_centers.py" }

```python title="pixel_centers.py"
--8<-- "assets/code/pixel_centers.py"
```

```text
Pillow:        [  0  64 191 255]
half-pixel:    [  0  64 191 255]
align corners: [  0  85 170 255]
u = i/s:       [  0 128 255 255]
```

Pillow matches the half-pixel rule. With `align_corners=True`, PyTorch instead places the centers of the corner
pixels on top of each other, $u = i\,(W_{\text{in}} - 1)/(W_{\text{out}} - 1)$, so the samples are a third of an
input pixel apart instead of half. The rule $u = i/s$, which some older code uses, samples each output pixel
$(s-1)/(2s)$ input pixels to the right of and below its true center. The picture then moves $(s-1)/2$ output
pixels left and up: half a pixel at ×2 and 1.5 pixels at ×4. [Lesson 3](../00-start-here/03-measure-psnr.md)
showed how much a shifted edge costs in PSNR, so the code that makes $y$ and the code that upsamples it must use the
same rule.

??? question "At $s=4$, where do the centers of the first two output pixels land?"
    At $u = 0.5/4 - 0.5 = -0.375$ and $u = 1.5/4 - 0.5 = -0.125$. Both lie inside the first input pixel, which
    covers $-0.5 \le u \le 0.5$.

## Common pitfalls

- **Width and height.** Pillow's `size` and `resize` use (width, height), while NumPy shapes start with rows. On a
  non-square image, swapping them stretches the picture.
- **Integer arithmetic.** `uint8` values wrap around: `np.uint8([96]) - np.uint8([100])` gives `[252]`, not −4.
  Convert to floating point before subtracting, as `psnr.py` does in Lesson 3.
- **Value range.** Libraries mix integers from 0 to 255 with floats from 0 to 1. Check the `dtype` and the range
  before computing PSNR, and round and clip floats before converting them back to `uint8`.
- **Extra channels.** A PNG with transparency opens as RGBA, with four channels. A palette PNG opens in mode `P`,
  whose values are palette indices, not brightness. Call `img.convert("RGB")` first.
- **Color round trips.** Pillow's `convert("YCbCr")` uses fast integer arithmetic. Converting the cat there and back
  changes 83.6% of its values, by up to 3 levels. Keep conversions in floating point when small differences matter.

??? note "Further reading"
    - **Gonzalez and Woods** (4th ed., 2018) — *Digital Image Processing*, chapters 2 and 3: sampling, quantization,
      and intensity transformations.
    - **Poynton** (2nd ed., 2012) — *Digital Video and HD: Algorithms and Interfaces*: gamma, luma, and chroma in
      depth.
    - W3C, [*A Standard Default Color Space for the Internet: sRGB*](https://www.w3.org/Graphics/Color/sRGB): the
      original sRGB proposal. The final standard, IEC 61966-2-1, uses the slightly corrected curve shown above.
    - Pillow, [`Image.convert`](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.convert):
      the luma weights behind `convert("L")`.
    - PyTorch, [`interpolate`](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.interpolate.html):
      what `align_corners` changes.

*Photo by Stefan van der Walt (CC0). [Chelsea the cat, scikit-image sample data](https://scikit-image.org/docs/stable/api/skimage.data.html#skimage.data.chelsea).*
{ .bb-prereq }

[**Next** Chapter 2 · Sampling, aliasing, and blur](02-sampling-aliasing-blur.md){ .bb-next }
