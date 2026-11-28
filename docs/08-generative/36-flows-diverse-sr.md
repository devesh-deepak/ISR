---
description: "Instead of one answer, can a model give us the whole distribution of plausible HR images?"
status: planned
---

# SR as sampling: normalizing flows and diverse SR

**Guiding question.** Instead of one answer, can a model give us the whole distribution of plausible HR images?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [25. Why PSNR-optimal looks blurry](../06-perceptual-real-world/25-perception-distortion.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.
    - **Era:** 2020–2021

## Learning goals

- Use SRFlow to show another way to sample candidate HR images conditioned on one LR input. Compare with point estimates and diffusion sampling.
- Invertible networks, exact likelihood, and sampling temperature.
- Hierarchical conditional flows (HCFlow), and the NTIRE 2021 'Learning the super-resolution space' challenge: diversity versus consistency with the input.

## Primary reading

- **Lugmayr et al.** (ECCV 2020) — [*SRFlow: Learning the Super-Resolution Space with Normalizing Flow*](https://arxiv.org/abs/2006.14200)
- **Liang et al.** (ICCV 2021) — [*Hierarchical Conditional Flow: A Unified Framework for Image Super-Resolution and Image Rescaling*](https://arxiv.org/abs/2108.05301)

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
