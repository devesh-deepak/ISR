---
description: "Can a model trained on billions of images 'know' what the missing detail should look like?"
status: planned
---

# Text-to-image diffusion priors for real-world SR

**Guiding question.** Can a model trained on billions of images 'know' what the missing detail should look like?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [38. Conditional diffusion SR](../38-diffusion-sr/index.md) · [28. Modeling real degradations](../../06-perceptual-real-world/28-real-degradations/index.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.
    - **Era:** 2023–2024

## Pages in this chapter

<!-- progress:here -->

## Learning goals

- Adapting a pretrained latent diffusion model to restoration: ControlNet-style adapters, time-aware encoders, and feature wrapping.
- Semantic prompts: tags and captions as extra conditioning.
- Fidelity versus realism, color shifts, content consistency (CCSR), and data curation at scale (DreamClear).
- The Stable Diffusion ×4 upscaler as a baseline.

## Primary reading

- **Sun et al.** (arXiv 2023) — [*Improving the Stability and Efficiency of Diffusion Models for Content Consistent Super-Resolution*](https://arxiv.org/abs/2401.00877)
- **Ai et al.** (NeurIPS 2024) — [*DreamClear: High-Capacity Real-World Image Restoration with Privacy-Safe Dataset Curation*](https://arxiv.org/abs/2410.18666)

<!--
WRITING SCAFFOLD (invisible on the website)
Chapter overview pages tell the story that connects the pages listed above.
Change `status: planned` to `status: draft` when you start, and to `status: done` when finished.

## The story of this chapter

## How the methods compare
| Method | Year | Key idea | Cost | Main weakness |
|---|---|---|---|---|

## Quick check
1.
2.
-->
