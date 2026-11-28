---
description: "How do we keep the realistic texture but lose the strange artifacts?"
status: planned
---

# Taming GAN artifacts: SFTGAN, RankSRGAN, SPSR, and LDL

**Guiding question.** How do we keep the realistic texture but lose the strange artifacts?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [26.3 ESRGAN](03-esrgan.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- Semantic priors with spatial feature transforms (SFTGAN), and the OST dataset.
- Optimizing toward a learned ranker of perceptual metrics (RankSRGAN).
- Gradient guidance to preserve structure (SPSR).
- Locally discriminative learning with an artifact map (LDL).

## Primary reading

- **Wang et al.** (CVPR 2018) — [*Recovering Realistic Texture in Image Super-resolution by Deep Spatial Feature Transform*](https://arxiv.org/abs/1804.02815)
- **Zhang et al.** (ICCV 2019) — [*RankSRGAN: Generative Adversarial Networks with Ranker for Image Super-Resolution*](https://arxiv.org/abs/1908.06382)
- **Ma et al.** (CVPR 2020) — [*Structure-Preserving Super Resolution with Gradient Guidance*](https://arxiv.org/abs/2003.13081)
- **Liang et al.** (CVPR 2022) — [*Details or Artifacts: A Locally Discriminative Learning Approach to Realistic Image Super-Resolution*](https://arxiv.org/abs/2203.09195)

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
