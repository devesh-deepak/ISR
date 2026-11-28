---
description: "Can we precompute a small regressor per dictionary atom and skip sparse coding at test time?"
status: planned
---

# Anchored neighborhood regression: ANR and A+

**Guiding question.** Can we precompute a small regressor per dictionary atom and skip sparse coding at test time?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [11.1 Sparse coding](01-sparse-coding.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Kernel ridge regression for SR as a precursor.
- Anchored neighborhood regression: one ridge regressor per anchor atom, precomputed offline.
- A+: learn the regressors from training samples near each anchor. Speed and quality versus sparse coding.

## Lab

- Implement a tiny ANR on T91 patches and compare it against bicubic on Set5.

## Primary reading

- **Timofte, De Smet & Van Gool** (ICCV 2013) — [*Anchored neighborhood regression for fast example-based super-resolution*](https://openaccess.thecvf.com/content_iccv_2013/html/Timofte_Anchored_Neighborhood_Regression_2013_ICCV_paper.html)
- **Timofte, De Smet & Van Gool** (ACCV 2014) — [*A+: Adjusted anchored neighborhood regression for fast super-resolution*](https://doi.org/10.1007/978-3-319-16817-3_8)
- **Kim & Kwon** (TPAMI 2010) — [*Single-image super-resolution using sparse regression and natural image prior*](https://doi.org/10.1109/TPAMI.2010.25)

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
