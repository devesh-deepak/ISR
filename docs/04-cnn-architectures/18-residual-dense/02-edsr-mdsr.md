---
description: "Why did removing batch normalization make SR networks better?"
status: planned
---

# EDSR and MDSR: enhanced deep residual networks

**Guiding question.** Why did removing batch normalization make SR networks better?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [18.1 SRResNet](01-srresnet.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Removing batch normalization, residual scaling, and the L1 loss.
- Scaling width and depth; pretraining at ×2 to initialize ×3 and ×4.
- MDSR: a multiscale design with a shared body and scale-specific heads.
- Geometric self-ensemble (EDSR+) and the NTIRE 2017 win.

## Primary reading

- **Lim et al.** (CVPRW 2017) — [*Enhanced deep residual networks for single image super-resolution*](https://openaccess.thecvf.com/content_cvpr_2017_workshops/w12/html/Lim_Enhanced_Deep_Residual_CVPR_2017_paper.html)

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
