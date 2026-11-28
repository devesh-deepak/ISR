---
description: "Which distillation and control ideas made one-step real-world SR competitive?"
status: planned
---

# One-step models: TSD-SR, AddSR, S3Diff, InvSR, and PiSA-SR

**Guiding question.** Which distillation and control ideas made one-step real-world SR competitive?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [41.3 OSEDiff](03-osediff.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- Compare few-step and one-step approaches, starting with target score distillation (TSD-SR).
- Adversarial diffusion distillation for SR (AddSR) and degradation-guided one-step SR (S3Diff).
- Diffusion inversion with an arbitrary number of steps (InvSR).
- Separately adjustable pixel-level and semantic-level strength with dual LoRA (PiSA-SR).

## Primary reading

- **Dong et al.** (CVPR 2025) — [*TSD-SR: one-step diffusion with target score distillation for real-world image super-resolution*](https://openaccess.thecvf.com/content/CVPR2025/html/Dong_TSD-SR_One-Step_Diffusion_with_Target_Score_Distillation_for_Real-World_Image_CVPR_2025_paper.html)
- **Xie et al.** (arXiv 2024) — [*AddSR: Accelerating Diffusion-based Blind Super-Resolution with Adversarial Diffusion Distillation*](https://arxiv.org/abs/2404.01717)
- **Zhang et al.** (arXiv 2024) — [*Degradation-Guided One-Step Image Super-Resolution with Diffusion Priors*](https://arxiv.org/abs/2409.17058)
- **Yue et al.** (CVPR 2025) — [*Arbitrary-steps Image Super-resolution via Diffusion Inversion*](https://arxiv.org/abs/2412.09013)
- **Sun et al.** (CVPR 2025) — [*Pixel-level and Semantic-level Adjustable Super-resolution: A Dual-LoRA Approach*](https://arxiv.org/abs/2412.03017)

<!--
WRITING SCAFFOLD (invisible on the website)
1. When you start this page, change `status: planned` to `status: draft` in the front matter.
2. Move the sections you need above this comment and fill them in. Delete the ones you don't need.
3. When the page is finished, set `status: done` and add an entry to the study log.

## Why it matters

## The idea in plain language

## How it works
Inputs and outputs, assumptions, processing flow. Equations or tensor shapes.

## Worked example

## Minimal code

## Strengths and failure modes

## Quick check
1.
2.
3.

## Where does the detail come from?

## Notes and open questions
-->
