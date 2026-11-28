---
description: "Enlarge a small image four times with bicubic interpolation in a few lines of Python, and see what it can and cannot do."
status: done
needs: Python and Pillow       # shown with the lesson on the home page
time: 15 min
hide:
  - footer
---

# Run your first upscale

You will enlarge a 64 × 64 image to 256 × 256 with bicubic interpolation and compare it with the original. With
Python 3 already installed it takes about 15 minutes, and it runs on any computer's CPU.
{ .bb-lead }

## Get the two images

Download both into a new folder:

- [cat-small.png](../assets/img/lessons/cat-small.png){ download="cat-small.png" } — the 64 × 64 input
- [cat-original.png](../assets/img/lessons/cat-original.png){ download="cat-original.png" } — the 256 × 256
  original, for comparison

Then install Pillow, the standard Python library for images:

```bash
python -m pip install pillow
```

If your computer calls Python `python3`, use `python3` here and in every command below.

## Run bicubic upscaling

Save this as `upscale.py` in the same folder, or [download it](../assets/code/upscale.py){ download="upscale.py" }:

```python title="upscale.py"
--8<-- "assets/code/upscale.py"
```

Run it from that folder:

```bash
python upscale.py
```

It prints the two sizes and saves `cat-bicubic.png` and `cat-nearest.png` next to the originals:

```text
input size:  (64, 64)
output size: (256, 256)
```

## Compare the whiskers

Open your three large images side by side at the same zoom and look at the whiskers. Here is the same region of each,
enlarged three times:

<figure class="bb-gallery bb-gallery--three" style="--item: 240px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![Nearest-neighbor enlargement: the whiskers turn into blocks](../assets/img/lessons/cat-whiskers-nearest.png){ width="240" height="240" }<span class="bb-gallery__label">Nearest neighbor</span></div>
<div class="bb-gallery__item" markdown="span">![Bicubic enlargement: smooth, with the whiskers gone](../assets/img/lessons/cat-whiskers-bicubic.png){ width="240" height="240" }<span class="bb-gallery__label">Bicubic</span></div>
<div class="bb-gallery__item" markdown="span">![The original: sharp whiskers](../assets/img/lessons/cat-whiskers-original.png){ width="240" height="240" }<span class="bb-gallery__label">Original</span></div>
</div>
<figcaption>The same 80 × 80 region of each 256 × 256 image. Full images: <a href="../../assets/img/lessons/cat-nearest.png">nearest</a>, <a href="../../assets/img/lessons/cat-bicubic.png">bicubic</a>, <a href="../../assets/img/lessons/cat-original.png">original</a>.</figcaption>
</figure>

- **Nearest neighbor** copies the value of the closest small pixel into every new pixel, so edges turn into stairs.
- **Bicubic** computes each new value from the 16 nearest small pixels with a smooth curve. Edges are smooth, but the
  whiskers are gone.
- **The original** still has them. The detail was lost when the photo was shrunk. Nearest neighbor only copies the
  small image's 4,096 values, and bicubic computes new values from those same samples, so neither can bring back what
  the samples do not contain.

??? question "Quick check: why can't bicubic restore the whiskers?"
    A whisker is about one pixel wide in the original. Shrinking by four averaged it with its neighbors, so the small
    image holds only a faint trace of it. Bicubic interpolates between the small image's pixels, so it has no way of
    knowing that a thin bright line was there.

## How bicubic picks each new pixel

Most pixels of the enlarged image fall between the pixels of the small one, so each method needs a rule for filling
them in:

| Method | Pixels it uses | Result |
| --- | --- | --- |
| Nearest neighbor | The closest one | Blocky |
| Bilinear | The 2 × 2 closest, weighted by distance | Smooth, a little blurry |
| Bicubic | The 4 × 4 closest, weighted by a smooth curve | Smooth, slightly sharper |

Bicubic gives a small negative weight to the farthest pixels, which keeps edges a little crisper than bilinear.
Chapter [5. Interpolation](../02-classical/05-interpolation/index.md) works through the math.

## Common pitfalls

- **Libraries disagree on "bicubic".** Pillow, OpenCV, and PyTorch use slightly different curves and edge handling,
  so the same command can give slightly different images and scores. Use Pillow throughout these lessons;
  [5.2 Bicubic](../02-classical/05-interpolation/02-bicubic.md) explains the differences.
- **Shrinking needs care too.** Before shrinking, Pillow smooths the image so that fine patterns do not turn into
  false ones, an effect called *aliasing*. The small cat was made that way, with
  `original.resize((64, 64), Image.BICUBIC)`. Chapter
  [2. Sampling, aliasing & blur](../01-image-formation/02-sampling-aliasing-blur.md) shows what happens without it.

**Next →** [Lesson 3 · Measure it with PSNR](03-measure-psnr.md): put a number on how close each enlargement is to
the original.
{ .bb-next }

??? note "Further reading"
    - **Keys** (IEEE TASSP 1981) — [*Cubic convolution interpolation for digital image processing*](https://doi.org/10.1109/TASSP.1981.1163711):
      the paper behind bicubic interpolation.
    - Pillow documentation, [*Image.resize*](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.resize).
