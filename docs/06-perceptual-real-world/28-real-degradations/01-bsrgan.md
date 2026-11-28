---
description: "Can randomly shuffling blur, downsampling, noise, and JPEG cover real-world degradations?"
status: planned
---

# BSRGAN: a practical degradation model

*Can randomly shuffling blur, downsampling, noise, and JPEG cover real-world degradations?*
{ .bb-lead }

**Before this:** [28. Modeling real degradations](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - BSRGAN's degradation randomization: shuffled order, varied kernels, camera-sensor noise, and double JPEG.
    - Training a blind ESRGAN-style model on it.

??? note "Further reading"

    - **Zhang, Liang, Van Gool & Timofte** (ICCV 2021) — [*Designing a practical degradation model for deep blind image super-resolution*](https://openaccess.thecvf.com/content/ICCV2021/papers/Zhang_Designing_a_Practical_Degradation_Model_for_Deep_Blind_Image_Super-Resolution_ICCV_2021_paper.pdf)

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
