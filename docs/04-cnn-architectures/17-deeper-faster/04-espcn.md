---
description: "How did one rearrangement layer make real-time video SR possible?"
status: planned
---

# ESPCN: efficient sub-pixel convolution

**Guiding question.** How did one rearrangement layer make real-time video SR possible?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [17.3 FSRCNN](03-fsrcnn.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- LR-space computation followed by subpixel convolution (PixelShuffle).
- Why subpixel convolution is equivalent to a strided transposed convolution, but cheaper.
- Real-time 1080p video SR on a 2016 GPU.

## Primary reading

- **Shi et al.** (CVPR 2016) — [*Real-time single image and video super-resolution using an efficient sub-pixel convolutional neural network*](https://openaccess.thecvf.com/content_cvpr_2016/papers/Shi_Real-Time_Single_Image_CVPR_2016_paper.pdf)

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
