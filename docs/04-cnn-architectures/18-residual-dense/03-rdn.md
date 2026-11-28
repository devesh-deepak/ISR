---
description: "Can every layer see every earlier layer's features?"
status: planned
---

# RDN: residual dense networks

**Guiding question.** Can every layer see every earlier layer's features?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [18.2 EDSR & MDSR](02-edsr-mdsr.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Dense feature reuse in residual dense blocks, and contiguous memory.
- Local and global feature fusion.
- SRDenseNet as a precursor.

## Primary reading

- **Zhang et al.** (CVPR 2018) — [*Residual dense network for image super-resolution*](https://openaccess.thecvf.com/content_cvpr_2018/html/Zhang_Residual_Dense_Network_CVPR_2018_paper.html)
- **Tong, Li, Liu & Gao** (ICCV 2017) — [*Image super-resolution using dense skip connections*](https://openaccess.thecvf.com/content_ICCV_2017/papers/Tong_Image_Super-Resolution_Using_ICCV_2017_paper.pdf)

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
