---
description: "What happens when you scale the prior (SDXL), the data, and the captions?"
status: planned
---

# SUPIR: scaling up restoration

**Guiding question.** What happens when you scale the prior (SDXL), the data, and the captions?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [40. Text-to-image priors](index.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- A large adaptor around SDXL, trained on large-scale curated data.
- Multimodal captions from a vision-language model as prompts; negative prompts for quality.
- Restoration-guided sampling to limit fidelity drift.

## Primary reading

- **Yu et al.** (CVPR 2024) — [*Scaling Up to Excellence: Practicing Model Scaling for Photo-Realistic Image Restoration In the Wild*](https://arxiv.org/abs/2401.13627)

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
