---
description: "Why does minimizing pixel error produce smooth results, and what is the price of realism?"
status: planned
---

# From pixel fidelity to perceptual quality

*Why does minimizing pixel error produce smooth results, and what is the price of realism?*
{ .bb-lead }

**Before this:** [4. The inverse problem and types of super-resolution](../01-image-formation/04-inverse-problem.md) · [23. Quality metrics in depth](../05-evaluation/23-metrics.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Explain why averaging several plausible details looks smooth: the MMSE estimate from Chapter 4, seen in real outputs.
    - The perception–distortion trade-off: no method can be both optimally accurate and perfectly natural-looking.
    - The PIRM 2018 challenge: evaluating methods in perception–distortion regions with the Perceptual Index.

    **Lab**

    - Average ten plausible HR textures that share one LR image. Measure the PSNR of the average and of each sample, then compare them visually.

??? note "Further reading"

    - **Blau & Michaeli** (CVPR 2018) — [*The perception-distortion tradeoff*](https://openaccess.thecvf.com/content_cvpr_2018/html/Blau_The_Perception-Distortion_Tradeoff_CVPR_2018_paper.html)
    - **Blau et al.** (ECCVW 2018) — [*The 2018 PIRM Challenge on Perceptual Image Super-resolution*](https://arxiv.org/abs/1809.07517)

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
