---
description: "Can a new patch be written as a weighted mix of its nearest training patches?"
status: planned
---

# Neighbor embedding

**Guiding question.** Can a new patch be written as a weighted mix of its nearest training patches?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [10. Example-based SR](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Locally linear embedding intuition: LR and HR patch manifolds share local geometry.
- Compute reconstruction weights from K nearest LR neighbors and apply them to the HR neighbors.
- Nonnegative neighbor embedding, the paper that introduced the Set5 benchmark.

## Primary reading

- **Chang, Yeung & Xiong** (CVPR 2004) — [*Super-resolution through neighbor embedding*](https://doi.org/10.1109/CVPR.2004.1315043)
- **Bevilacqua et al.** (BMVC 2012) — [*Low-complexity single-image super-resolution based on nonnegative neighbor embedding*](https://doi.org/10.5244/C.26.135)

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
