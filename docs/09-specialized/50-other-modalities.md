---
description: "What new information, and what new constraints, come with other sensors and geometries?"
status: planned
---

# Depth, thermal, stereo, light-field, and 360° SR

**Guiding question.** What new information, and what new constraints, come with other sensors and geometries?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [3. The forward degradation model](../01-image-formation/03-degradation-model.md) · [18. Residual & dense backbones](../04-cnn-architectures/18-residual-dense/index.md)

## Learning goals

- Guided depth SR using an aligned RGB image (deformable kernel networks).
- Thermal SR and the PBVS thermal challenges.
- Stereo SR with parallax attention (PASSRnet, NAFSSR).
- Light-field SR by spatial–angular disentangling (DistgSSR).
- Omnidirectional (360°) SR with distortion-aware transformers (OSRT).

## Primary reading

- **Kim et al.** (IJCV 2021) — [*Deformable kernel networks for guided depth map upsampling*](https://arxiv.org/abs/1903.11286)
- **Wang et al.** (CVPR 2019) — [*Learning Parallax Attention for Stereo Image Super-Resolution*](https://arxiv.org/abs/1903.05784)
- **Chu et al.** (CVPRW 2022) — [*NAFSSR: Stereo Image Super-Resolution Using NAFNet*](https://arxiv.org/abs/2204.08714)
- **Wang et al.** (TPAMI 2022) — [*Disentangling Light Fields for Super-Resolution and Disparity Estimation*](https://arxiv.org/abs/2202.10603)
- **Yu et al.** (CVPR 2023) — [*OSRT: Omnidirectional Image Super-Resolution with Distortion-aware Transformer*](https://arxiv.org/abs/2302.03453)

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
