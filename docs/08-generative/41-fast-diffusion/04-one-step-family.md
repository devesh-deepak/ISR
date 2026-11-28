---
description: "Which distillation and control ideas made one-step real-world SR competitive?"
status: planned
---

# One-step models: TSD-SR, AddSR, S3Diff, InvSR, and PiSA-SR

*Which distillation and control ideas made one-step real-world SR competitive?*
{ .bb-lead }

**Before this:** [41.3 OSEDiff](03-osediff.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - Compare few-step and one-step approaches, starting with target score distillation (TSD-SR).
    - Adversarial diffusion distillation for SR (AddSR) and degradation-guided one-step SR (S3Diff).
    - Diffusion inversion with an arbitrary number of steps (InvSR).
    - Separately adjustable pixel-level and semantic-level strength with dual LoRA (PiSA-SR).

??? note "Further reading"

    - **Dong et al.** (CVPR 2025) — [*TSD-SR: one-step diffusion with target score distillation for real-world image super-resolution*](https://openaccess.thecvf.com/content/CVPR2025/html/Dong_TSD-SR_One-Step_Diffusion_with_Target_Score_Distillation_for_Real-World_Image_CVPR_2025_paper.html)
    - **Xie et al.** (arXiv 2024) — [*AddSR: Accelerating Diffusion-based Blind Super-Resolution with Adversarial Diffusion Distillation*](https://arxiv.org/abs/2404.01717)
    - **Zhang et al.** (arXiv 2024) — [*Degradation-Guided One-Step Image Super-Resolution with Diffusion Priors*](https://arxiv.org/abs/2409.17058)
    - **Yue et al.** (CVPR 2025) — [*Arbitrary-steps Image Super-resolution via Diffusion Inversion*](https://arxiv.org/abs/2412.09013)
    - **Sun et al.** (CVPR 2025) — [*Pixel-level and Semantic-level Adjustable Super-resolution: A Dual-LoRA Approach*](https://arxiv.org/abs/2412.03017)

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
