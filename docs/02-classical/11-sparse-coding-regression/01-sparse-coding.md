---
description: "If every patch is a sparse combination of dictionary atoms, can LR and HR patches share the same code?"
status: planned
---

# Super-resolution via sparse representation

**Guiding question.** If every patch is a sparse combination of dictionary atoms, can LR and HR patches share the same code?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [11. Sparse coding & regression](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Coupled LR/HR dictionaries trained jointly, and sparse coefficients that transfer between them.
- Solving for the code (L1 minimization) and enforcing global consistency with back-projection.
- Zeyde et al.'s faster simplification (K-SVD and OMP), the paper that introduced Set14.
- The T91 training set and the gradient features that became standard.

## Primary reading

- **Yang, Wright, Huang & Ma** (IEEE TIP 2010) — [*Image super-resolution via sparse representation*](https://pubmed.ncbi.nlm.nih.gov/20483687/)
- **Zeyde, Elad & Protter** (Curves and Surfaces 2010) — [*On single image scale-up using sparse-representations*](https://doi.org/10.1007/978-3-642-27413-8_47)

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
