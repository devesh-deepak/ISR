---
description: "Why apply the degradation pipeline twice?"
status: planned
---

# Real-ESRGAN: high-order degradation

*Why apply the degradation pipeline twice?*
{ .bb-lead }

**Before this:** [28.1 BSRGAN](01-bsrgan.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - The high-order synthetic training pipeline.
    - Sinc filters to simulate ringing and overshoot.
    - A U-Net discriminator with spectral normalization.
    - Why Real-ESRGAN became a default real-world upscaler, and where it oversmooths.

??? note "Further reading"

    - **Wang, Xie, Dong & Shan** (ICCVW 2021) — [*Real-ESRGAN: training real-world blind super-resolution with pure synthetic data*](https://openaccess.thecvf.com/content/ICCV2021W/AIM/papers/Wang_Real-ESRGAN_Training_Real-World_Blind_Super-Resolution_With_Pure_Synthetic_Data_ICCVW_2021_paper.pdf)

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
