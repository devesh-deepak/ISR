---
description: "If the sinc is the 'perfect' reconstruction filter, why don't we use it?"
status: planned
---

# Lanczos, B-splines, and the ideal sinc

*If the sinc is the 'perfect' reconstruction filter, why don't we use it?*
{ .bb-lead }

**Before this:** [5.2 Bicubic](02-bicubic.md) · [2. Sampling, aliasing, and blur](../../01-image-formation/02-sampling-aliasing-blur.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Nearby pixels of the same image. Interpolation adds no new information.

    **Learning goals**

    - The sinc kernel as the ideal band-limited reconstructor, and why its infinite support and slow decay cause ringing.
    - Windowed sinc: Lanczos-2 and Lanczos-3.
    - B-spline interpolation with prefiltering, and the sharpness–ringing–aliasing trade-off.

    **Lab**

    - Plot the kernels and their frequency responses side by side; upscale a fine-stripe pattern with each.

??? note "Further reading"

    - **Unser** (IEEE Signal Processing Magazine 1999) — [*Splines: a perfect fit for signal and image processing*](https://doi.org/10.1109/79.799930)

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
