---
description: "Which parts of the classical burst pipeline should be learned?"
status: planned
---

# Deep burst SR: DBSR, BIPNet, and Burstormer

*Which parts of the classical burst pipeline should be learned?*
{ .bb-lead }

**Before this:** [52.1 Handheld multi-frame SR](01-handheld.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.

    **Learning goals**

    - DBSR: learned flow-based alignment and attention-based fusion on RAW bursts.
    - Deep reparametrization of the MAP objective, and end-to-end learning with Lucas–Kanade alignment.
    - BIPNet and Burstormer: pseudo-burst features and transformer fusion.

??? note "Further reading"

    - **Bhat, Danelljan, Van Gool & Timofte** (CVPR 2021) — [*Deep burst super-resolution*](https://openaccess.thecvf.com/content/CVPR2021/html/Bhat_Deep_Burst_Super-Resolution_CVPR_2021_paper.html)
    - **Bhat et al.** (ICCV 2021) — [*Deep Reparametrization of Multi-Frame Super-Resolution and Denoising*](https://arxiv.org/abs/2108.08286)
    - **Lecouat et al.** (ICCV 2021) — [*Lucas-Kanade Reloaded: End-to-End Super-Resolution from Raw Image Bursts*](https://arxiv.org/abs/2104.06191)
    - **Dudhane et al.** (CVPR 2022) — [*Burst Image Restoration and Enhancement*](https://arxiv.org/abs/2110.03680)
    - **Dudhane et al.** (CVPR 2023) — [*Burstormer: Burst Image Restoration and Enhancement Transformer*](https://arxiv.org/abs/2304.01194)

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
