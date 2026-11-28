---
description: "Can we steer each denoising step so that its low frequencies match the reference?"
status: planned
---

# ILVR: iterative latent variable refinement

**Guiding question.** Can we steer each denoising step so that its low frequencies match the reference?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [39. Training-free diffusion solvers](index.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- Replace the low-pass content of each intermediate sample with that of the noised LR image.
- Controlling the strength via the scale of the low-pass filter.

## Primary reading

- **Choi et al.** (ICCV 2021) — [*ILVR: Conditioning Method for Denoising Diffusion Probabilistic Models*](https://arxiv.org/abs/2108.02938)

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
