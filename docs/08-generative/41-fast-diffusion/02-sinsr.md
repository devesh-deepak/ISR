---
description: "Can a deterministic mapping distilled from ResShift do the job in one step?"
status: planned
---

# SinSR: single-step diffusion SR

**Guiding question.** Can a deterministic mapping distilled from ResShift do the job in one step?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [41.1 ResShift](01-resshift.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- Derive a deterministic sampling path, then distill it into one step.
- A consistency-preserving loss that uses the ground truth.

## Primary reading

- **Wang et al.** (CVPR 2024) — [*SinSR: diffusion-based image super-resolution in a single step*](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_SinSR_Diffusion-Based_Image_Super-Resolution_in_a_Single_Step_CVPR_2024_paper.html)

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
