---
description: "Learn what a digital image stores and what resolution measures, from pixels and color to gamma and pixel coordinates."
status: planned
---

# Images as sampled signals

*What does a digital image store, and what does resolution measure?*
{ .bb-lead }

**Before this:** [Lesson 3 · Compare upscaling methods with PSNR](../00-start-here/03-measure-psnr.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Pixels, channels, tensors, and image dimensions. Resolution versus sharpness, and spatial versus intensity resolution.
    - Grayscale, RGB, luminance and chroma (YCbCr, the color space behind the 'Y-channel PSNR' that SR papers report), pixel ranges, and bit depth.
    - Gamma-encoded (sRGB) values versus linear light, and why resizing in linear light can differ from resizing gamma-encoded values.
    - Pixel coordinate conventions: pixel centers versus corners, the half-pixel offset, and PyTorch's `align_corners`. Why a ×2 upsample can silently shift an image by half a pixel.
    - Read a pixel grid and trace the dimensions of an image from input through output.

    **Lab**

    - Load an image and print its shape, dtype, and range. Convert RGB → YCbCr (BT.601) and back, and measure the round-trip error.
    - Downscale a fine test pattern in sRGB and in linear light, and compare the results.

??? note "Further reading"

    - **Gonzalez & Woods** (4th ed., 2018) — *Digital Image Processing, chapters 2–3*
    - **Poynton** (2nd ed., 2012) — *Digital Video and HD: Algorithms and Interfaces (chapters on gamma and luma)*

<!--
WRITING TEMPLATE (invisible on the site; the full template is in templates/page-template.md)
Only pages with `status: done` are published. Set `status: draft` while you write.
The plan box above is an author note: it is never published, so keep it or delete it.
Lessons add `hide: [footer]` to the front matter and end with one Next block. Readers should meet the title, a
two-sentence lead, and then the first example or action; keep "Before this" only if the page needs a file or idea
from an earlier one.

## <What to look for: name the example>

## <Try it: name the action>

??? question "Quick check"

## How it works

## Common pitfalls

**Next →** [Next page](../path.md)
{ .bb-next }
-->
