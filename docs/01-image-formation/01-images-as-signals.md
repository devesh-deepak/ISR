---
description: "What exactly is a digital image, and what does 'resolution' really mean?"
status: planned
---

# Images as sampled signals

**Guiding question.** What exactly is a digital image, and what does 'resolution' really mean?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [0.3 Toolkit & running examples](../00-start-here/03-toolkit.md)

## Learning goals

- Pixels, channels, tensors, and image dimensions. Resolution versus sharpness, and spatial versus intensity resolution.
- Grayscale, RGB, luminance and chroma (YCbCr, the color space behind the 'Y-channel PSNR' that SR papers report), pixel ranges, and bit depth.
- Gamma-encoded (sRGB) values versus linear light, and why resizing in linear light can differ from resizing gamma-encoded values.
- Pixel coordinate conventions: pixel centers versus corners, the half-pixel offset, and PyTorch's `align_corners`. Why a ×2 upsample can silently shift an image by half a pixel.
- Read a pixel grid and trace the dimensions of an image from input through output.

## Lab

- Load an image and print its shape, dtype, and range. Convert RGB → YCbCr (BT.601) and back, and measure the round-trip error.
- Downscale a fine test pattern in sRGB and in linear light, and compare the results.

## Primary reading

- **Gonzalez & Woods** (4th ed., 2018) — *Digital Image Processing, chapters 2–3*
- **Poynton** (2nd ed., 2012) — *Digital Video and HD: Algorithms and Interfaces (chapters on gamma and luma)*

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
