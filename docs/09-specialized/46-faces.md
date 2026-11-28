---
description: "How do strong face priors restore detail, and how do they go wrong?"
status: planned
---

# Face super-resolution and restoration

**Guiding question.** How do strong face priors restore detail, and how do they go wrong?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [30. Generative priors before diffusion](../06-perceptual-real-world/30-generative-priors/index.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- Face hallucination: from class-specific priors to learned models.
- Geometric priors: landmarks and parsing maps (FSRNet).
- Generative priors (GPEN, GFPGAN) and codebook priors (VQFR, CodeFormer).
- Identity preservation (face-recognition similarity) versus realism, and fairness across demographic groups.

## Primary reading

- **Liu, Shum & Freeman** (IJCV 2007) — [*Face hallucination: theory and practice*](https://doi.org/10.1007/s11263-006-0029-5)
- **Chen et al.** (CVPR 2018) — [*FSRNet: End-to-End Learning Face Super-Resolution with Facial Priors*](https://arxiv.org/abs/1711.10703)
- **Wang et al.** (CVPR 2021) — [*Towards Real-World Blind Face Restoration with Generative Facial Prior*](https://arxiv.org/abs/2101.04061)
- **Yang et al.** (CVPR 2021) — [*GAN Prior Embedded Network for Blind Face Restoration in the Wild*](https://arxiv.org/abs/2105.06070)
- **Gu et al.** (ECCV 2022) — [*VQFR: Blind Face Restoration with Vector-Quantized Dictionary and Parallel Decoder*](https://arxiv.org/abs/2205.06803)
- **Zhou et al.** (NeurIPS 2022) — [*Towards Robust Blind Face Restoration with Codebook Lookup Transformer*](https://arxiv.org/abs/2206.11253)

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
