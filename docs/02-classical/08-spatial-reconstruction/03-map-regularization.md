---
description: "How do assumptions about natural images turn an ill-posed problem into a solvable one?"
status: planned
---

# MAP estimation and regularization

**Guiding question.** How do assumptions about natural images turn an ill-posed problem into a solvable one?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [8. Spatial-domain reconstruction](index.md) · [4. The inverse problem & taxonomy](../../01-image-formation/04-inverse-problem.md)
    - **Where the detail comes from:** Assumptions about natural images (smoothness, sparse edges) written as a prior.

## Learning goals

- Regularized least squares and Tikhonov regularization; the closed-form solution and its link to Wiener filtering.
- The probabilistic reading: data term = negative log-likelihood, regularizer = negative log-prior. Robust data terms for outliers.
- Edge-preserving priors: Huber–Markov random fields and total variation (TV).
- Choosing the regularization weight $\lambda$: the L-curve and the discrepancy principle.
- Optimizers: gradient descent, conjugate gradient, and proximal methods.

## Lab

- Solve the same ×2 problem with no prior, a Tikhonov prior, and a TV prior; sweep $\lambda$ and plot PSNR.

## Primary reading

- **Schultz & Stevenson** (IEEE TIP 1996) — [*Extraction of high-resolution frames from video sequences*](https://doi.org/10.1109/83.503915)
- **Rudin, Osher & Fatemi** (Physica D 1992) — [*Nonlinear total variation based noise removal algorithms*](https://doi.org/10.1016/0167-2789(92)90242-F)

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
