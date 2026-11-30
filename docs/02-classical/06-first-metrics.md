---
description: "Beyond PSNR: what does SSIM add, and which conventions make benchmark scores comparable?"
status: planned
---

# Measuring quality, part 1: MSE, PSNR, and SSIM

*Beyond PSNR: what does SSIM add, and which conventions make benchmark scores comparable?*
{ .bb-lead }

**Before this:** [Lesson 3 · Compare upscaling methods with PSNR](../00-start-here/03-measure-psnr.md) · [5. Interpolation](05-interpolation/index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Recap MAE, MSE, and PSNR from Lesson 3, and show how the pixel range changes the formula.
    - SSIM: luminance, contrast, and structure terms, window size, and why SSIM and PSNR can disagree.
    - A preview of benchmark conventions (Y channel, border shave, rounding to 8 bits), just enough to compare interpolation methods fairly. The full protocol comes in Part V.
    - Limits: very different distortions can have identical MSE.

    **Lab**

    - Implement PSNR and SSIM yourself, compare against scikit-image, and score nearest, bilinear, bicubic, and Lanczos on the clean ×4 pair.

??? note "Further reading"

    - **Wang, Bovik, Sheikh & Simoncelli** (IEEE TIP 2004) — [*Image quality assessment: from error visibility to structural similarity*](https://doi.org/10.1109/TIP.2003.819861)
    - **Wang & Bovik** (IEEE Signal Processing Magazine 2009) — [*Mean squared error: Love it or leave it?*](https://doi.org/10.1109/MSP.2008.930649)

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
