---
description: "Can interpolation follow edges instead of blurring across them?"
status: planned
---

# Edge-directed interpolation and sharpening

**Guiding question.** Can interpolation follow edges instead of blurring across them?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [5.2 Bicubic](02-bicubic.md)
    - **Where the detail comes from:** Nearby pixels of the same image. Interpolation adds no new information.

## Learning goals

- New edge-directed interpolation (NEDI): estimate local covariance at low resolution and reuse it at high resolution.
- Edge-guided interpolation by directional filtering and data fusion.
- Unsharp masking and optional wavelet- or frequency-domain sharpening as classical single-image variants. They boost contrast, not information.

## Lab

- Compare NEDI and bicubic on diagonal edges and text; mark where each produces jaggies or ringing.

## Primary reading

- **Li & Orchard** (IEEE TIP 2001) — [*New edge-directed interpolation*](https://doi.org/10.1109/83.951537)
- **Zhang & Wu** (IEEE TIP 2006) — [*An edge-guided image interpolation algorithm via directional filtering and data fusion*](https://doi.org/10.1109/TIP.2006.877407)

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
