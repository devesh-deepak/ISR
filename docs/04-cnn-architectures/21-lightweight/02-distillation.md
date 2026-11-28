---
description: "Can a network keep only part of its features at each step and still be accurate?"
status: planned
---

# Feature distillation: IDN, IMDN, RFDN, and RLFN

**Guiding question.** Can a network keep only part of its features at each step and still be accurate?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [21.1 CARN](01-carn.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Information distillation: split channels, keep some, and refine the rest (IDN → IMDN).
- Residual feature distillation (RFDN) and its AIM 2020 win.
- RLFN: dropping the multi-branch design for runtime, and its NTIRE 2022 win.

## Primary reading

- **Hui et al.** (CVPR 2018) — [*Fast and Accurate Single Image Super-Resolution via Information Distillation Network*](https://arxiv.org/abs/1803.09454)
- **Hui et al.** (ACM MM 2019) — [*Lightweight Image Super-Resolution with Information Multi-distillation Network*](https://arxiv.org/abs/1909.11856)
- **Liu et al.** (ECCVW 2020) — [*Residual Feature Distillation Network for Lightweight Image Super-Resolution*](https://arxiv.org/abs/2009.11551)
- **Kong et al.** (CVPRW 2022) — [*Residual Local Feature Network for Efficient Super-Resolution*](https://arxiv.org/abs/2205.07514)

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
