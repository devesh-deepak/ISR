---
description: "Why do two papers report different PSNR for the same model, and how do we avoid that?"
status: planned
---

# A reproducible evaluation protocol

*Why do two papers report different PSNR for the same model, and how do we avoid that?*
{ .bb-lead }

**Before this:** [23. Quality metrics in depth](23-metrics.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Fix degradation, test splits, scale, image range, cropping or border shave, and RGB or Y-channel evaluation. Record the exact color conversion and whether PSNR is averaged across images or derived from pooled errors.
    - Generate LR images the same way as the papers you compare with (usually MATLAB-style bicubic), and round and clip outputs to 8 bits before scoring.
    - Inspect smooth regions, text, line patterns, faces, and repetitive textures at matching zoom. Record ringing, oversharpening, texture hallucination, and tiling seams.
    - Report fidelity and perceptual measures together when both matter. Include data consistency checks, failure cases, training budget, self-ensemble use, and controlled ablations.

    **Lab**

    - Run bicubic, SRCNN, and a stronger CNN under one metric script, then change only the protocol and explain how the reported score changes.

??? note "Further reading"

    - **Wang, Chen & Hoi** (TPAMI 2021) — [*Deep learning for image super-resolution: a survey*](https://pubmed.ncbi.nlm.nih.gov/32217470/)
    - **Yang et al.** (IEEE TMM 2019) — [*Deep Learning for Single Image Super-Resolution: A Brief Review*](https://arxiv.org/abs/1808.03344)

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
