---
description: "What if the chain started from the LR image instead of pure noise?"
status: planned
---

# ResShift: diffusion by residual shifting

**Guiding question.** What if the chain started from the LR image instead of pure noise?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [41. Fewer steps](index.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- Use ResShift to explain a shorter process shaped by the LR–HR residual (about 15 steps).
- A flexible noise schedule that trades fidelity against realism.

## Primary reading

- **Yue, Wang & Loy** (NeurIPS 2023) — [*ResShift: efficient diffusion model for image super-resolution by residual shifting*](https://proceedings.neurips.cc/paper_files/paper/2023/hash/2ac2eac5098dba08208807b65c5851cc-Abstract-Conference.html)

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
