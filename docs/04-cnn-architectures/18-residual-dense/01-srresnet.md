---
description: "What happens when ResNet's residual blocks are brought to SR?"
status: planned
---

# SRResNet: residual blocks for SR

**Guiding question.** What happens when ResNet's residual blocks are brought to SR?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [18. Residual & dense backbones](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Residual blocks with batch normalization, a global skip, and PixelShuffle upsampling.
- SRResNet as the PSNR-oriented generator inside SRGAN (Chapter 26).

## Primary reading

- **Ledig et al.** (CVPR 2017) — [*Photo-Realistic Single Image Super-Resolution Using a Generative Adversarial Network*](https://openaccess.thecvf.com/content_cvpr_2017/html/Ledig_Photo-Realistic_Single_Image_CVPR_2017_paper.html)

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
