---
description: "Does diffusing only the residual make diffusion SR easier?"
status: planned
---

# SRDiff: residual diffusion with an LR encoder

**Guiding question.** Does diffusing only the residual make diffusion SR easier?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [38.1 SR3](01-sr3.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- Predict the residual between the HR image and the upsampled LR image instead of the full image.
- An LR encoder to condition every denoising step.

## Primary reading

- **Li et al.** (Neurocomputing 2022) — [*SRDiff: Single Image Super-Resolution with Diffusion Probabilistic Models*](https://arxiv.org/abs/2104.14951)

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
