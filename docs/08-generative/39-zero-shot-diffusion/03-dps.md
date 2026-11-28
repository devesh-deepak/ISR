---
description: "How do we handle noisy or nonlinear observations?"
status: planned
---

# Diffusion posterior sampling (DPS)

**Guiding question.** How do we handle noisy or nonlinear observations?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [39.2 DDRM & DDNM](02-ddrm-ddnm.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- Approximate the likelihood gradient through the denoised estimate.
- Robustness to measurement noise, and the cost of extra gradient computations.
- Generative diffusion priors for unknown degradations (GDP).

## Primary reading

- **Chung et al.** (ICLR 2023) — [*Diffusion Posterior Sampling for General Noisy Inverse Problems*](https://arxiv.org/abs/2209.14687)
- **Fei et al.** (CVPR 2023) — [*Generative Diffusion Prior for Unified Image Restoration and Enhancement*](https://arxiv.org/abs/2304.01247)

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
