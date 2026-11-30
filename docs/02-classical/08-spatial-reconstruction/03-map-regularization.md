---
description: "How do assumptions about natural images turn an ill-posed problem into a solvable one?"
status: planned
---

# MAP estimation and regularization

*How do assumptions about natural images turn an ill-posed problem into a solvable one?*
{ .bb-lead }

**Before this:** [8. Spatial-domain reconstruction](index.md) · [4. The inverse problem and types of super-resolution](../../01-image-formation/04-inverse-problem.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Assumptions about natural images (smoothness, sparse edges) written as a prior.

    **Learning goals**

    - Regularized least squares and Tikhonov regularization; the closed-form solution and its link to Wiener filtering.
    - The probabilistic reading: data term = negative log-likelihood, regularizer = negative log-prior. Robust data terms for outliers.
    - Edge-preserving priors: Huber–Markov random fields and total variation (TV).
    - Choosing the regularization weight $\lambda$: the L-curve and the discrepancy principle.
    - Optimizers: gradient descent, conjugate gradient, and proximal methods.

    **Lab**

    - Solve the same ×2 problem with no prior, a Tikhonov prior, and a TV prior; sweep $\lambda$ and plot PSNR.

??? note "Further reading"

    - **Schultz & Stevenson** (IEEE TIP 1996) — [*Extraction of high-resolution frames from video sequences*](https://doi.org/10.1109/83.503915)
    - **Rudin, Osher & Fatemi** (Physica D 1992) — [*Nonlinear total variation based noise removal algorithms*](https://doi.org/10.1016/0167-2789(92)90242-F)

<!--
WRITING TEMPLATE (invisible on the site; the full template is in templates/page-template.md)
Only pages with `status: done` are published. Set `status: draft` while you write.
The plan box above is an author note: it is never published, so keep it or delete it.
Lessons add `hide: [footer]` to the front matter and end with one Next block. Readers should meet the title, a
two-sentence lead, and then the first example or action; keep "Before this" only if the page needs a file or idea
from an earlier one.

## <What to look for: name the example>

## <Try it: name the action>

??? question "Quick check"

## How it works

## Common pitfalls

**Next →** [Next page](../path.md)
{ .bb-next }
-->
