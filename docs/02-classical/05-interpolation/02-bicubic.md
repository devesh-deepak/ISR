---
description: "Why does 'bicubic' give different numbers in MATLAB, Pillow, OpenCV, and PyTorch?"
status: planned
---

# Bicubic interpolation and its many implementations

*Why does 'bicubic' give different numbers in MATLAB, Pillow, OpenCV, and PyTorch?*
{ .bb-lead }

**Before this:** [5.1 Nearest & bilinear](01-nearest-bilinear.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Nearby pixels of the same image. Interpolation adds no new information.

    **Learning goals**

    - Keys' cubic convolution kernel and its free parameter $a$: −0.5 in MATLAB and Pillow, −0.75 in OpenCV and PyTorch.
    - Interpolation versus resizing. When downscaling, MATLAB and Pillow widen the kernel (antialiasing), OpenCV's `INTER_CUBIC` does not, and PyTorch does only with `antialias=True`.
    - Overshoot and ringing near edges, and why bicubic looks sharper than bilinear.
    - Why benchmark LR images are traditionally made with MATLAB's `imresize`, and how to reproduce them in Python.

    **Lab**

    - Upscale the same LR image with four libraries; compute pairwise differences and PSNR against the HR image.

??? note "Further reading"

    - **Keys** (IEEE TASSP 1981) — [*Cubic convolution interpolation for digital image processing*](https://doi.org/10.1109/TASSP.1981.1163711)
    - **Mitchell & Netravali** (SIGGRAPH 1988) — [*Reconstruction filters in computer graphics*](https://doi.org/10.1145/378456.378514)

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
