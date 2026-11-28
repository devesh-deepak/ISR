---
description: "How does a windowed transformer reconstruct pixels?"
status: planned
---

# SwinIR: image restoration with Swin transformers

**Guiding question.** How does a windowed transformer reconstruct pixels?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [32. IPT & SwinIR](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Shallow convolutional features → residual Swin Transformer blocks → reconstruction head.
- Shifted windows, padding, and two places where convolution still matters.
- Classical, lightweight, and real-world variants, and Swin2SR as a follow-up.

## Primary reading

- **Liang et al.** (ICCVW 2021) — [*SwinIR: image restoration using Swin transformer*](https://openaccess.thecvf.com/content/ICCV2021W/AIM/papers/Liang_SwinIR_Image_Restoration_Using_Swin_Transformer_ICCVW_2021_paper.pdf)
- **Conde et al.** (ECCVW 2022) — [*Swin2SR: SwinV2 Transformer for Compressed Image Super-Resolution and Restoration*](https://arxiv.org/abs/2209.11345)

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
