---
description: "Why combine channel attention with window attention, and overlap the windows?"
status: planned
---

# HAT: the hybrid attention transformer

**Guiding question.** Why combine channel attention with window attention, and overlap the windows?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [33.1 Local attribution maps](01-lam.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Use HAT to explain combined channel and window attention.
- Overlapping cross-attention between neighboring windows.
- Same-task pretraining on ImageNet, HAT-L, and scaling.

## Primary reading

- **Chen et al.** (CVPR 2023) — [*Activating more pixels in image super-resolution transformer*](https://openaccess.thecvf.com/content/CVPR2023/html/Chen_Activating_More_Pixels_in_Image_Super-Resolution_Transformer_CVPR_2023_paper.html)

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
