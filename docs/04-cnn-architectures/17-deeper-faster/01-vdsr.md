---
description: "Why does predicting only the missing detail make a 20-layer network trainable?"
status: planned
---

# VDSR: very deep residual learning

**Guiding question.** Why does predicting only the missing detail make a 20-layer network trainable?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [17. Deeper & faster CNNs](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Deeper features (20 layers of 3 × 3 convolutions) and global image residual learning.
- High learning rates with adjustable gradient clipping.
- One network for several scales by training on mixed scale factors.

## Primary reading

- **Kim, Lee & Lee** (CVPR 2016) — [*Accurate image super-resolution using very deep convolutional networks*](https://openaccess.thecvf.com/content_cvpr_2016/html/Kim_Accurate_Image_Super-Resolution_CVPR_2016_paper.html)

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
