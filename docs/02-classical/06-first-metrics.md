---
description: "How do we tell, with a number, whether one upscaled image is better than another?"
status: planned
---

# Measuring quality, part 1: MSE, PSNR, and SSIM

**Guiding question.** How do we tell, with a number, whether one upscaled image is better than another?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [5. Interpolation](05-interpolation/index.md)

## Learning goals

- MAE, MSE, and PSNR. Work through PSNR for one tiny example and show how the pixel range changes the formula.
- SSIM: luminance, contrast, and structure terms, window size, and why SSIM and PSNR can disagree.
- A preview of benchmark conventions (Y channel, border shave, rounding to 8 bits), just enough to compare interpolation methods fairly. The full protocol comes in Part V.
- Limits: very different distortions can have identical MSE.

## Lab

- Implement PSNR and SSIM yourself, compare against scikit-image, and score nearest, bilinear, bicubic, and Lanczos on the clean ×4 pair.

## Primary reading

- **Wang, Bovik, Sheikh & Simoncelli** (IEEE TIP 2004) — [*Image quality assessment: from error visibility to structural similarity*](https://doi.org/10.1109/TIP.2003.819861)
- **Wang & Bovik** (IEEE Signal Processing Magazine 2009) — [*Mean squared error: Love it or leave it?*](https://doi.org/10.1109/MSP.2008.930649)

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
