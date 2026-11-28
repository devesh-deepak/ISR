---
description: "Why apply the degradation pipeline twice?"
status: planned
---

# Real-ESRGAN: high-order degradation

**Guiding question.** Why apply the degradation pipeline twice?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [28.1 BSRGAN](01-bsrgan.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- The high-order synthetic training pipeline.
- Sinc filters to simulate ringing and overshoot.
- A U-Net discriminator with spectral normalization.
- Why Real-ESRGAN became a default real-world upscaler, and where it oversmooths.

## Primary reading

- **Wang, Xie, Dong & Shan** (ICCVW 2021) — [*Real-ESRGAN: training real-world blind super-resolution with pure synthetic data*](https://openaccess.thecvf.com/content/ICCV2021W/AIM/papers/Wang_Real-ESRGAN_Training_Real-World_Blind_Super-Resolution_With_Pure_Synthetic_Data_ICCVW_2021_paper.pdf)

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
