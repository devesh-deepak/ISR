---
description: "Enlarge a small image four times with bicubic interpolation in a few lines of Python, and inspect what it can and cannot do."
status: done
---

# Run your first upscale

You will enlarge a 64 × 64 image to 256 × 256 with bicubic interpolation, save the result, and compare it with the
original. It takes about 15 minutes and runs on any laptop.
{ .bb-lead }

**Before this:** [Lesson 1 · What is super-resolution?](01-problem-statement.md)
{ .bb-prereq }

## Get the two images

Make a new folder and download both images into it:

- [cat-small.png](../assets/img/lessons/cat-small.png){ download } — the 64 × 64 input
- [cat-original.png](../assets/img/lessons/cat-original.png){ download } — the 256 × 256 original, for comparison

Then install Pillow, the standard Python library for images:

```bash
pip install pillow
```

## Run bicubic upscaling

Save this as `upscale.py` in the same folder:

```python title="upscale.py"
from PIL import Image

small = Image.open("cat-small.png")
print("input size: ", small.size)

# Bicubic: each new pixel blends the 4 x 4 nearest pixels
bicubic = small.resize((256, 256), Image.Resampling.BICUBIC)
bicubic.save("cat-bicubic.png")
print("output size:", bicubic.size)

# For comparison: copy the single nearest pixel
nearest = small.resize((256, 256), Image.Resampling.NEAREST)
nearest.save("cat-nearest.png")
```

Run it from that folder:

```bash
python upscale.py
```

You should see the two sizes, and two new files, `cat-bicubic.png` and `cat-nearest.png`, should appear next to the
originals:

```text
input size:  (64, 64)
output size: (256, 256)
```

## Compare the whiskers

Open the three large images side by side at the same zoom:

<figure class="bb-triptych bb-triptych--three" markdown>
<div class="bb-triptych__item" markdown="span">![Nearest-neighbor enlargement: blocky](../assets/img/lessons/cat-nearest.png){ width="256" height="256" }<span class="bb-triptych__label">Nearest neighbor</span></div>
<div class="bb-triptych__item" markdown="span">![Bicubic enlargement: smooth but soft](../assets/img/lessons/cat-bicubic.png){ width="256" height="256" }<span class="bb-triptych__label">Bicubic</span></div>
<div class="bb-triptych__item" markdown="span">![The original photo](../assets/img/lessons/cat-original.png){ width="256" height="256" }<span class="bb-triptych__label">Original</span></div>
<figcaption>The same 256 × 256 region three times. Select an image to see it larger.</figcaption>
</figure>

- **Nearest neighbor** copies each small pixel into a 4 × 4 block, so edges look like stairs.
- **Bicubic** blends the 16 nearest pixels with a smooth curve. Edges are smooth, but the whiskers and the fine fur
  are gone.
- **The original** still has them. The detail was lost when the photo was shrunk, and neither method can bring it back:
  both only rearrange the 4,096 pixels of the small image.

??? question "Quick check: why can't bicubic restore the whiskers?"
    A whisker is about one pixel wide in the original. Shrinking by four averaged it with its neighbors, so the small
    image holds only a faint trace of it. Bicubic interpolates between the small image's pixels, so it has no way of
    knowing that a thin bright line was there.

## How bicubic picks each new pixel

Most pixels of the enlarged image fall between the pixels of the small one, so each method needs a rule for filling
them in:

| Method | Pixels it looks at | Result |
| --- | --- | --- |
| Nearest neighbor | The closest one | Blocky |
| Bilinear | The 2 × 2 closest, weighted by distance | Smooth, a little blurry |
| Bicubic | The 4 × 4 closest, weighted by a smooth curve | Smooth, slightly sharper |

Bicubic gives a small negative weight to the farthest pixels, which keeps edges a little crisper than bilinear. Chapter
[5. Interpolation](../02-classical/05-interpolation/index.md) works through the math.

## Common pitfalls

- **Libraries disagree on "bicubic".** Pillow, OpenCV, and PyTorch use slightly different curves and edge handling, so
  the same command can give slightly different images and scores. Use Pillow throughout these lessons;
  [5.2 Bicubic](../02-classical/05-interpolation/02-bicubic.md) explains the differences.
- **Shrinking needs care too.** Before shrinking, Pillow smooths the image so that fine patterns do not turn into false
  ones, an effect called *aliasing*. The small cat was made that way, with
  `original.resize((64, 64), Image.Resampling.BICUBIC)`. Chapter
  [2. Sampling, aliasing & blur](../01-image-formation/02-sampling-aliasing-blur.md) shows what happens without it.

**Next →** [Lesson 3 · Measure it with PSNR](03-measure-psnr.md): put a number on how close each enlargement is to the
original.
{ .bb-next }

??? note "Further reading"
    - **Keys** (IEEE TASSP 1981) — [*Cubic convolution interpolation for digital image processing*](https://doi.org/10.1109/TASSP.1981.1163711):
      the paper behind bicubic interpolation.
    - Pillow documentation, [*Image.resize*](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.resize).
