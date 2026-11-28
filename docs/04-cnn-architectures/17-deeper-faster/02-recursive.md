---
description: "Can we get depth without adding parameters by reusing the same layers?"
status: planned
---

# Recursive networks: DRCN, DRRN, and MemNet

**Guiding question.** Can we get depth without adding parameters by reusing the same layers?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [17.1 VDSR](01-vdsr.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Weight sharing across recursions and the parameter–depth trade-off.
- DRCN: recursive supervision and skip connections to ease training.
- DRRN's recursive residual units and MemNet's gated memory blocks.
- Why recursion saves parameters but not computation.

## Primary reading

- **Kim et al.** (CVPR 2016) — [*Deeply-Recursive Convolutional Network for Image Super-Resolution*](https://arxiv.org/abs/1511.04491)
- **Tai, Yang & Liu** (CVPR 2017) — [*Image super-resolution via deep recursive residual network*](https://openaccess.thecvf.com/content_cvpr_2017/html/Tai_Image_Super-Resolution_via_CVPR_2017_paper.html)
- **Tai et al.** (ICCV 2017) — [*MemNet: A Persistent Memory Network for Image Restoration*](https://arxiv.org/abs/1708.02209)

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
