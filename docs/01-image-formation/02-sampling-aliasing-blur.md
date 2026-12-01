---
description: "See why fine patterns turn into moiré when they are sampled too coarsely, and how blur changes a scene before it becomes pixels."
status: done
hide:
  - footer
---

# Sampling, aliasing, and blur

Why do fine patterns turn into moiré, and what happens to a scene before it becomes pixels? Shrink the zone plate
from Lesson 3 with and without a filter, then measure how three kinds of blur remove fine detail.
{ .bb-lead }

**Before this:** [1. Images as sampled signals](01-images-as-signals.md)
{ .bb-prereq }

## Keep every fourth pixel

The *zone plate* from [Lesson 3](../00-start-here/03-measure-psnr.md) is a test image of rings that get finer away
from the center. Every one of its 256 × 256 pixels follows one formula: at a distance of $r$ pixels from the center,
the value is $127.5+127.5\cos(\pi r^2/256)$, rounded to a whole number. We make a 64 × 64 LR image from it in three
ways:

1. Keep every fourth pixel in each direction and drop the rest.
2. Average each 4 × 4 block of pixels. Lesson 3 made its LR zone plate this way.
3. Let Pillow's bicubic resize compute the values.

<figure class="bb-gallery bb-gallery--three" style="--item: 256px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![LR zone plate made by keeping every fourth pixel, covered in false ring centers](../assets/img/image-formation/sampling-zoneplate-every4.png){ width="256" height="256" }<span class="bb-gallery__label">Every 4th pixel</span></div>
<div class="bb-gallery__item" markdown="span">![LR zone plate made by 4 × 4 averaging, with faint false rings around the real center](../assets/img/image-formation/sampling-zoneplate-box.png){ width="256" height="256" }<span class="bb-gallery__label">4 × 4 average</span></div>
<div class="bb-gallery__item" markdown="span">![LR zone plate made by Pillow's bicubic resize, with rings only near the center](../assets/img/image-formation/sampling-zoneplate-bicubic.png){ width="256" height="256" }<span class="bb-gallery__label">Pillow bicubic</span></div>
</div>
<figcaption>Three 64 × 64 LR images of the same zone plate, shown at ×4. Keeping every fourth pixel fills the image with false ring centers. The 4 × 4 average leaves faint copies of them. Pillow's bicubic resize keeps only the real rings near the middle.</figcaption>
</figure>

The HR zone plate has one ring center. The extra centers in the first image are *aliasing*: detail too fine for the
coarse grid comes out as a false, coarser pattern. A repeating false pattern like this is called *moiré*. Averaging
removes most of it, and Pillow's bicubic resize removes nearly all of it. The rest of the chapter explains why.

## Waves above the limit fold back

A pattern that repeats every $p$ pixels has a *spatial frequency* of $1/p$ cycles per pixel. Stripes that alternate
between two values from one pixel to the next repeat every two pixels, so their frequency is 0.5 cycles per pixel.
No grid can hold a finer pattern: 0.5 cycles per pixel is the grid's *Nyquist limit*.

A wave above the limit doesn't vanish when we sample it. Its samples match those of a slower wave. A cosine with 7/8
of a cycle per sample gives exactly the same samples as a cosine with 1/8 of a cycle per sample, because for every
whole number $n$,

$$
\cos\left(2\pi\cdot\tfrac{7}{8}n\right)=\cos\left(2\pi n-2\pi\cdot\tfrac{1}{8}n\right)=\cos\left(2\pi\cdot\tfrac{1}{8}n\right).
$$

In general, a frequency $f$ in cycles per sample shows up as $|f-\mathrm{round}(f)|$, its distance from the nearest
whole number. Every frequency folds back into the range from 0 to 0.5.

<figure class="bb-diagram" markdown="0">
  <div class="bb-diagram__panels" data-search-exclude="true">
--8<-- "assets/diagrams/sampling-alias-wave.svg"
--8<-- "assets/diagrams/sampling-alias-fold.svg"
  </div>
  <figcaption><strong>Same samples, two waves:</strong> nine samples fit a wave with 7/8 of a cycle per sample and a wave with 1/8 of a cycle per sample equally well. <strong>Apparent frequency:</strong> above the limit of 0.5, frequencies fold back down, so 7/8 looks like 1/8.</figcaption>
</figure>

### Find the limit in the zone plate

Keeping every $s$-th pixel puts the samples $s$ HR pixels apart, so the limit drops to $1/(2s)$ cycles per HR pixel:
0.125 at $s=4$. In the zone plate, the argument of the cosine, $\pi r^2/256$, grows by about $2\pi r/256$ from one
pixel to the next. That is the fraction $r/256$ of a full cycle of $2\pi$, so the rings at radius $r$ have a *local
frequency* of $r/256$ cycles per pixel. They reach the LR limit of 0.125 at $r=32$ HR pixels, 8 LR pixels from the
center. Beyond roughly that radius, the rings are too fine for the LR grid.

At $r=64$ HR pixels, the rings complete one cycle per LR pixel. Every sample lands at the same point of a cycle, so
the samples look flat, like the middle of a ring system. That is why the false centers in [Figure 2.1](#figure-2-1) sit on a grid
16 LR pixels apart.

??? question "Why do the corners of the HR zone plate show false rings too?"
    The corners are about 180 pixels from the center, where the local frequency is 180/256 ≈ 0.70 cycles per
    pixel. That is above the HR grid's own limit of 0.5, so the HR image aliases there.

### Images as sums of waves

Any image can be built by adding 2D waves: stripes with different frequencies, directions, and strengths. The
*Fourier transform* finds the strength of each wave, and together those strengths form the image's *spectrum*.
Sampling folds every part of the spectrum above the limit back below it, where it mixes with the real low
frequencies. The zone plate makes the folding easy to see, because near any point its rings form an almost straight
set of stripes, and their frequency grows with the distance from the center.

??? question "Stripes repeat every 3 pixels. If you keep every second pixel, what period do they appear to have?"
    Their frequency is 1/3 of a cycle per HR pixel, which is 2/3 of a cycle per LR pixel. That folds to
    $|2/3-1|=1/3$, so the stripes appear to repeat every 3 LR pixels, or 6 HR pixels: twice as coarse as they are.

## Filter before you decimate

To *decimate* an image is to keep every $s$-th pixel. Once fine detail has aliased, it looks exactly like real coarse
detail, so it has to be removed before decimation. An *antialiasing filter* does this. It is a *low-pass filter*: it
keeps slow changes and removes fast ones. Averaging each 4 × 4 block is one such filter. Pillow's bicubic resize is
another: when it shrinks an image four times, it stretches Lesson 2's cubic kernel to cover 16 HR pixels. That is the
wider filter that Lesson 2 mentioned.

<figure class="bb-diagram" markdown="0">
  <div class="bb-diagram__panels" data-search-exclude="true">
--8<-- "assets/diagrams/sampling-weights-box.svg"
--8<-- "assets/diagrams/sampling-weights-bicubic.svg"
--8<-- "assets/diagrams/sampling-filter-response.svg"
  </div>
  <figcaption><strong>4 × 4 average</strong> and <strong>Bicubic ×4:</strong> the weights that each filter gives the HR pixels around one LR pixel, along one axis. <strong>Contrast kept:</strong> the fraction of a wave's contrast that each filter keeps at each frequency. An ideal filter would keep everything up to the LR limit and nothing above it.</figcaption>
</figure>

At the LR limit of 0.125 cycles per HR pixel, the average keeps 65% of the contrast and the bicubic filter keeps 49%.
Above 0.25, the average still keeps up to 27%, which is why faint false rings remain. The bicubic filter keeps less
than 1% there. It removes more aliasing than the average, but it also softens the real rings just below the limit.
Every antialiasing filter trades leftover aliasing against blur.

### Shrink the zone plate yourself

Download the HR zone plate into a new folder. [Download `zoneplate-hr.png`](../assets/img/lessons/zoneplate-hr.png){ download="zoneplate-hr.png" }

The scripts in this chapter use NumPy and Pillow.

```bash
python -m pip install numpy pillow
```

Save the script as `zoneplate_decimate.py` in the same folder and run it. It makes and saves the three LR images of
[Figure 2.1](#figure-2-1). [Download `zoneplate_decimate.py`](../assets/code/zoneplate_decimate.py){ download="zoneplate_decimate.py" }

```python title="zoneplate_decimate.py"
--8<-- "assets/code/zoneplate_decimate.py"
```

```text
every4   std  90.0
box      std   9.7
bicubic  std   1.0
```

More than 16 LR pixels from the center, every ring is too fine for the 64 × 64 grid. A good antialiasing filter
should leave that region nearly flat gray, so any contrast there is false. The script prints the standard deviation
of the LR values in that region. Keeping every fourth pixel gives about 90, the value for a cosine that swings
between 0 and 255. Averaging lowers it to 9.7 and the bicubic filter to 1.0.

## Blur spreads each point

Before a camera samples a scene, its lens blurs it. Photograph a single bright point and you get a small spot: the
*point spread function* (PSF), written $k$. Every point of the scene spreads into the same spot, and the blurred
image is the sum of all those spots. This operation is *convolution*, written $x \ast k$ for an image $x$. We use
three PSFs:

- A *Gaussian* PSF is a soft round spot, a common general model of lens blur. Ours is a 7 × 7 kernel with a standard
  deviation of $\sigma=1.6$ pixels, the blur of the BD benchmark in [Chapter 3](03-degradation-model.md).
- A *disk* models defocus: an out-of-focus lens spreads a point into a uniform disk. Ours has a radius of 3 pixels.
- A *line* models motion: if the camera moves during the exposure, each point smears along the path. Ours is a
  horizontal line 10 pixels long.

<figure class="bb-gallery bb-gallery--four" style="--item: 192px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![Sharp crop of the cat's left eye](../assets/img/image-formation/sampling-eye-original.png){ width="192" height="192" }<span class="bb-gallery__label">Sharp</span></div>
<div class="bb-gallery__item" markdown="span">![The eye after Gaussian blur, evenly softened](../assets/img/image-formation/sampling-eye-gaussian.png){ width="192" height="192" }<span class="bb-gallery__label">Gaussian</span></div>
<div class="bb-gallery__item" markdown="span">![The eye after disk blur, evenly softened](../assets/img/image-formation/sampling-eye-disk.png){ width="192" height="192" }<span class="bb-gallery__label">Disk</span></div>
<div class="bb-gallery__item" markdown="span">![The eye after horizontal motion blur, smeared sideways](../assets/img/image-formation/sampling-eye-motion.png){ width="192" height="192" }<span class="bb-gallery__label">Motion</span></div>
</div>
<figcaption>A 96 × 96 crop around the cat's left eye, shown at ×2. The Gaussian and the disk soften every edge. Motion smears the left and right sides of the eye, while its top and bottom edges stay sharper.</figcaption>
</figure>

### Measure the contrast each blur keeps

Blurring a wave of stripes gives a wave with the same frequency and less contrast. The fraction of contrast that
survives at each frequency is the *modulation transfer function* (MTF). It is the magnitude of the Fourier transform
of the PSF, which is called the *optical transfer function* (OTF).

<figure class="bb-diagram" markdown="0">
  <div class="bb-diagram__panels" data-search-exclude="true">
--8<-- "assets/diagrams/sampling-psf-shapes.svg"
--8<-- "assets/diagrams/sampling-mtf.svg"
  </div>
  <figcaption><strong>Three point spread functions:</strong> the image of one bright point under each blur, scaled so the brightest weight is white. <strong>Contrast kept (MTF):</strong> along a row, the Gaussian and the disk keep similar contrast up to about 0.15 cycles per pixel. Then the disk drops almost to zero near 0.2, while the motion blur reaches exactly zero at every multiple of 0.1.</figcaption>
</figure>

The image of one bright point is the PSF itself, so the script builds each PSF directly on a 40 × 40 grid. It takes
the 2D Fourier transform and prints the MTF along a row at four frequencies. Save and run `psf_mtf.py`.
[Download `psf_mtf.py`](../assets/code/psf_mtf.py){ download="psf_mtf.py" }

```python title="psf_mtf.py"
--8<-- "assets/code/psf_mtf.py"
```

```text
cycles/px  0.05  0.10  0.20  0.25
gaussian   0.90  0.64  0.13  0.02
disk       0.89  0.61  0.01  0.10
motion     0.64  0.00  0.00  0.14
```

At 0.1 cycles per pixel, stripes repeat every 10 pixels. The 10-pixel motion blur averages exactly one period of
them, so they become flat gray and the MTF is 0.00. The disk keeps only 1% of the contrast at 0.2 cycles per pixel,
and the Gaussian keeps 2% at 0.25. A wave with zero contrast is gone, and nothing done to the blurred image alone can
bring it back. A wave with a little contrast left is still there, but noise can easily hide it.
[Chapter 4](04-inverse-problem.md) builds on both cases.

??? question "Which periods does the 10-pixel motion blur erase completely?"
    Every period that fits a whole number of times into 10 pixels: 10, 5, 10/3, and 2.5 pixels. Those are the
    frequencies 0.1, 0.2, 0.3, and 0.4 cycles per pixel, the zeros of the motion curve.

## The sensor samples the blurred image

### Each pixel averages over its area

A sensor pixel doesn't measure the light at a single point. It collects all the light that falls on its sensitive
area during the exposure, which amounts to a box blur the size of that area followed by one sample per pixel. The
*fill factor* is the fraction of each pixel's area that collects light. When the whole pixel collects light, the box
is one pixel wide and its MTF at the Nyquist limit is $\sin(\pi/2)/(\pi/2)\approx 0.64$. It also passes much of what
lies above the limit, so the pixel area alone is a weak antialiasing filter, and a smaller fill factor makes it
weaker still. Lens blur removes more.

### Each pixel sees one color

Most cameras put a color filter over each pixel, so each pixel measures only red, green, or blue. In the common
*Bayer* pattern, each 2 × 2 tile has one red, two green, and one blue filter. *Demosaicing* estimates the two missing
colors at every pixel from its neighbors. Red and blue samples sit on every second row and column, so for those
colors the limit is 0.25 cycles per pixel, half that of the full grid. Fine detail can therefore turn into false
colors. Many cameras put a thin optical low-pass filter in front of the sensor to reduce them, and some leave it out
to keep more detail.

<figure class="bb-diagram" markdown="0">
  <div class="bb-diagram__panels" data-search-exclude="true">
--8<-- "assets/diagrams/sampling-bayer.svg"
--8<-- "assets/diagrams/sampling-bayer-red.svg"
  </div>
  <figcaption><strong>Bayer mosaic:</strong> half the pixels measure green. <strong>Red samples only:</strong> red, like blue, is sampled on every second row and column, a grid twice as coarse as the sensor's.</figcaption>
</figure>

### Diffraction blurs even a perfect lens

Light spreads out as it passes through a lens aperture, so even a perfect lens images a point as a small bright spot
with faint rings around it, the *Airy disk*. Its diameter, measured to the first dark ring, is about
$2.44\,\lambda N$, where $\lambda$ is the wavelength of the light and $N$ is the lens's f-number. The table compares
a phone camera and a large-sensor camera for green light ($\lambda=0.55$ µm), assuming perfect lenses.

| Camera | Aperture | Airy disk | Pixels across |
| --- | --- | --- | --- |
| Phone, 1 µm pixels | f/1.8 | 2.4 µm | 2.4 |
| Large sensor, 6 µm pixels | f/8 | 10.7 µm | 1.8 |

The finest pattern a sensor can record repeats every two pixels. A common rule of thumb says that diffraction starts
to limit detail once the Airy disk is wider than about two pixels. The phone is past that point, and the large-sensor
camera at f/8 is close to it. Beyond it, smaller pixels add samples but little new detail. Real lenses add their own
aberrations, so their blur is larger than these figures.

## Common pitfalls

- **Decimating without a filter.** `x[::s, ::s]` and nearest-neighbor resizing keep one sample per block, so fine
  detail aliases. Some libraries don't filter by default either: PyTorch's `F.interpolate` defaults to
  `antialias=False`, and OpenCV recommends `INTER_AREA` rather than its default `INTER_LINEAR` for shrinking. Check
  what your downsampler does before you trust its output.
- **Blur sizes in different units.** A Gaussian is set by its standard deviation $\sigma$, but libraries also ask for
  a kernel size or call $\sigma$ a radius: Pillow's `ImageFilter.GaussianBlur(radius)` takes $\sigma$, and OpenCV's
  `GaussianBlur` takes both a kernel size and $\sigma$. Report both, as in "7 × 7, $\sigma=1.6$".

??? note "Further reading"
    - **Shannon** (Proc. IRE 1949) — [*Communication in the Presence of Noise*](https://doi.org/10.1109/JRPROC.1949.232969):
      the sampling theorem behind the Nyquist limit.
    - **Smith** (online book) — [*The Scientist and Engineer's Guide to Digital Signal Processing*, chapter 3](https://www.dspguide.com/ch3.htm):
      sampling and aliasing, with clear figures.

*Photo by Stefan van der Walt (CC0). [Chelsea the cat, scikit-image sample data](https://scikit-image.org/docs/stable/api/skimage.data.html#skimage.data.chelsea).*
{ .bb-prereq }

[**Next** Chapter 3 · The degradation model](03-degradation-model.md){ .bb-next }
