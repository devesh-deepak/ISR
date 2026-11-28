---
description: "How do you make Stable Diffusion respect an LR input without retraining it?"
status: planned
---

# StableSR: exploiting a diffusion prior

**Guiding question.** How do you make Stable Diffusion respect an LR input without retraining it?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [40. Text-to-image priors](index.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- Use StableSR to illustrate a pretrained diffusion prior adapted to restoration: a time-aware encoder injects LR features into a frozen model.
- Controllable feature wrapping to trade fidelity against realism.
- Progressive aggregation sampling for arbitrary-size images.

## Primary reading

- **Wang, Yue, Zhou, Chan & Loy** (IJCV 2024) — [*Exploiting diffusion prior for real-world image super-resolution*](https://doi.org/10.1007/S11263-024-02168-7)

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
