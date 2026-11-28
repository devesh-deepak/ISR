---
description: "Can interpolation follow edges instead of blurring across them?"
status: planned
---

# Edge-directed interpolation and sharpening

*Can interpolation follow edges instead of blurring across them?*
{ .bb-lead }

**Before this:** [5.2 Bicubic](02-bicubic.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Nearby pixels of the same image. Interpolation adds no new information.

    **Learning goals**

    - New edge-directed interpolation (NEDI): estimate local covariance at low resolution and reuse it at high resolution.
    - Edge-guided interpolation by directional filtering and data fusion.
    - Unsharp masking and optional wavelet- or frequency-domain sharpening as classical single-image variants. They boost contrast, not information.

    **Lab**

    - Compare NEDI and bicubic on diagonal edges and text; mark where each produces jaggies or ringing.

??? note "Further reading"

    - **Li & Orchard** (IEEE TIP 2001) — [*New edge-directed interpolation*](https://doi.org/10.1109/83.951537)
    - **Zhang & Wu** (IEEE TIP 2006) — [*An edge-guided image interpolation algorithm via directional filtering and data fusion*](https://doi.org/10.1109/TIP.2006.877407)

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
