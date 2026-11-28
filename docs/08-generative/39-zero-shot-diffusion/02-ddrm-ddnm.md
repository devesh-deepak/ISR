---
description: "If the operator is linear, can we decompose it and generate only what it hides?"
status: planned
---

# DDRM and DDNM: spectral and null-space solvers

**Guiding question.** If the operator is linear, can we decompose it and generate only what it hides?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [39. Training-free diffusion solvers](index.md) · [4. The inverse problem & taxonomy](../../01-image-formation/04-inverse-problem.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- DDRM: run diffusion in the SVD domain of the degradation operator.
- DDNM: range–null space decomposition. Keep the range-space part fixed by the LR image and let diffusion fill the null space.

## Primary reading

- **Kawar et al.** (NeurIPS 2022) — [*Denoising Diffusion Restoration Models*](https://arxiv.org/abs/2201.11793)
- **Wang et al.** (ICLR 2023) — [*Zero-Shot Image Restoration Using Denoising Diffusion Null-Space Model*](https://arxiv.org/abs/2212.00490)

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
