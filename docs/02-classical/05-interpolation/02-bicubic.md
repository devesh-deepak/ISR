---
description: "Why does 'bicubic' give different numbers in MATLAB, Pillow, OpenCV, and PyTorch?"
status: planned
---

# Bicubic interpolation and its many implementations

**Guiding question.** Why does 'bicubic' give different numbers in MATLAB, Pillow, OpenCV, and PyTorch?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [5.1 Nearest & bilinear](01-nearest-bilinear.md)
    - **Where the detail comes from:** Nearby pixels of the same image. Interpolation adds no new information.

## Learning goals

- Keys' cubic convolution kernel and its free parameter $a$: −0.5 in MATLAB and Pillow, −0.75 in OpenCV and PyTorch.
- Interpolation versus resizing. When downscaling, MATLAB and Pillow widen the kernel (antialiasing), OpenCV's `INTER_CUBIC` does not, and PyTorch does only with `antialias=True`.
- Overshoot and ringing near edges, and why bicubic looks sharper than bilinear.
- Why benchmark LR images are traditionally made with MATLAB's `imresize`, and how to reproduce them in Python.

## Lab

- Upscale the same LR image with four libraries; compute pairwise differences and PSNR against the HR image.

## Primary reading

- **Keys** (IEEE TASSP 1981) — [*Cubic convolution interpolation for digital image processing*](https://doi.org/10.1109/TASSP.1981.1163711)
- **Mitchell & Netravali** (SIGGRAPH 1988) — [*Reconstruction filters in computer graphics*](https://doi.org/10.1145/378456.378514)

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
