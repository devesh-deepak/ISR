---
description: "Can we predict detail one ×2 step at a time?"
status: planned
---

# LapSRN: Laplacian pyramid networks

**Guiding question.** Can we predict detail one ×2 step at a time?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [20. Progressive & feedback networks](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Progressive ×2 stages that predict Laplacian-pyramid residuals.
- Charbonnier loss and deep supervision at every level.
- Parameter sharing across pyramid levels.

## Primary reading

- **Lai et al.** (CVPR 2017) — [*Deep Laplacian Pyramid Networks for Fast and Accurate Super-Resolution*](https://arxiv.org/abs/1704.03915)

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
