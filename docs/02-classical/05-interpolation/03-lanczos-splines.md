---
description: "If the sinc is the 'perfect' reconstruction filter, why don't we use it?"
status: planned
---

# Lanczos, B-splines, and the ideal sinc

**Guiding question.** If the sinc is the 'perfect' reconstruction filter, why don't we use it?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [5.2 Bicubic](02-bicubic.md) · [2. Sampling, aliasing & blur](../../01-image-formation/02-sampling-aliasing-blur.md)
    - **Where the detail comes from:** Nearby pixels of the same image. Interpolation adds no new information.

## Learning goals

- The sinc kernel as the ideal band-limited reconstructor, and why its infinite support and slow decay cause ringing.
- Windowed sinc: Lanczos-2 and Lanczos-3.
- B-spline interpolation with prefiltering, and the sharpness–ringing–aliasing trade-off.

## Lab

- Plot the kernels and their frequency responses side by side; upscale a fine-stripe pattern with each.

## Primary reading

- **Unser** (IEEE Signal Processing Magazine 1999) — [*Splines: a perfect fit for signal and image processing*](https://doi.org/10.1109/79.799930)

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
