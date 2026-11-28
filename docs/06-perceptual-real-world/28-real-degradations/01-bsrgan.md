---
description: "Can randomly shuffling blur, downsampling, noise, and JPEG cover real-world degradations?"
status: planned
---

# BSRGAN: a practical degradation model

**Guiding question.** Can randomly shuffling blur, downsampling, noise, and JPEG cover real-world degradations?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [28. Modeling real degradations](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- BSRGAN's degradation randomization: shuffled order, varied kernels, camera-sensor noise, and double JPEG.
- Training a blind ESRGAN-style model on it.

## Primary reading

- **Zhang, Liang, Van Gool & Timofte** (ICCV 2021) — [*Designing a practical degradation model for deep blind image super-resolution*](https://openaccess.thecvf.com/content/ICCV2021/papers/Zhang_Designing_a_Practical_Degradation_Model_for_Deep_Blind_Image_Super-Resolution_ICCV_2021_paper.pdf)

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
