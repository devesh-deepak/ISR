---
description: "Can one small CNN learn the whole patch-based pipeline end to end?"
status: planned
---

# SRCNN: the bridge from patches to end-to-end learning

**Guiding question.** Can one small CNN learn the whole patch-based pipeline end to end?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [11. Sparse coding & regression](../02-classical/11-sparse-coding-regression/index.md) · [14. Training an SR model](../03-dl-foundations/14-training.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.
    - **Era:** 2014

## Learning goals

- Follow bicubic enlargement, patch-feature extraction, nonlinear feature mapping, and HR reconstruction.
- Connect each stage to the earlier example-based and sparse-coding pipeline.
- Training details: T91 sub-images, MSE loss, the Y channel, and why deeper SRCNNs were hard to train at the time.
- The cost of running learned convolutions on the enlarged grid.

## Lab

- Train a small SRCNN and compare it against bicubic using the same input and metric implementation.

## Primary reading

- **Dong, Loy, He & Tang** (ECCV 2014) — [*Learning a deep convolutional network for image super-resolution*](https://mlanthology.org/eccv/2014/dong2014eccv-learning/)
- **Dong, Loy, He & Tang** (TPAMI 2016) — [*Image super-resolution using deep convolutional networks*](https://pubmed.ncbi.nlm.nih.gov/26761735/)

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
