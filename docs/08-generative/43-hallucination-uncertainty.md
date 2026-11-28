---
description: "When a generative model adds detail, how do we know whether it is evidence or invention?"
status: planned
---

# Evaluating generative SR: hallucination and uncertainty

**Guiding question.** When a generative model adds detail, how do we know whether it is evidence or invention?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [25. Why PSNR-optimal looks blurry](../06-perceptual-real-world/25-perception-distortion.md) · [39. Training-free diffusion solvers](39-zero-shot-diffusion/index.md)

## Learning goals

- Data-consistency checks: downsample the output and compare it with the input.
- Seed-variance maps as a cheap uncertainty estimate, and distribution-free uncertainty intervals.
- Hallucination scores and human studies for generative SR.
- Report generation settings (seed, steps, guidance, strength) so that results are reproducible.

## Lab

- Run a diffusion SR model with ten seeds; build a per-pixel variance map and compare it with the error map against the HR image.

## Primary reading

- **Ren et al.** (arXiv 2025) — [*Hallucination Score: Towards Mitigating Hallucinations in Generative Image Super-Resolution*](https://arxiv.org/abs/2507.14367)
- **Angelopoulos et al.** (ICML 2022) — [*Image-to-Image Regression with Distribution-Free Uncertainty Quantification and Applications in Imaging*](https://arxiv.org/abs/2202.05265)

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
