---
description: "Combine blur, downsampling, noise, and compression into one degradation model, then compare benchmark degradations with real camera pipelines."
status: planned
---

# The degradation model

*Which steps turn an HR image into an LR image, and how do we write them as one model?*
{ .bb-lead }

**Before this:** [2. Sampling, aliasing, and blur](02-sampling-aliasing-blur.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Write a simplified single-image model as $y = (x \ast k)\downarrow_s + n$, with HR image $x$, kernel $k$, downsampling factor $s$, and noise $n$. Add compression as a separate operator when needed.
    - Write the same model as one linear operator, $y = Ax + n$, and meet its adjoint $A^\top$ ('upsample, then blur'). Every reconstruction method later uses $A$ and $A^\top$.
    - Extend it to multiple views as $y_i = D_i B_i W_i x + n_i$, with warp $W_i$, blur $B_i$, and sampling $D_i$. Explain what changes for RAW versus processed RGB.
    - The standard benchmark degradations: BI (bicubic downsampling), BD (Gaussian blur, then downsampling), and DN (downsampling plus noise).
    - Compare a known bicubic degradation, a known blur-plus-downsampling pipeline, and an unknown real camera or Internet pipeline.
    - The camera pipeline (ISP): demosaicing, white balance, denoising, sharpening, tone mapping, and JPEG. These steps make real degradations nonlinear and spatially varying.

    **Lab**

    - Build selectable blur, downsampling, noise, and JPEG stages and inspect how their ordering changes the LR image.

??? note "Further reading"

    - **Elad & Feuer** (IEEE TIP 1997) — [*Restoration of a single superresolution image from several blurred, noisy, and undersampled measured images*](https://doi.org/10.1109/83.650118)
    - **Liu et al.** (TPAMI 2022) — [*Blind Image Super-Resolution: A Survey and Beyond*](https://arxiv.org/abs/2107.03055)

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
