---
description: "If the estimate doesn't explain the observations, can we push the error back into it?"
status: planned
---

# Iterative back-projection (IBP)

**Guiding question.** If the estimate doesn't explain the observations, can we push the error back into it?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [8. Spatial-domain reconstruction](index.md)
    - **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.

## Learning goals

- Explain IBP through a repeatable loop: degrade the current estimate, compare it with the observations, and back-project the residual.
- The back-projection kernel, convergence, and noise amplification.
- IBP as gradient descent on the data term, and why it needs a good initialization and a stopping rule.

## Lab

- Implement IBP on the shifted-frames example; plot the residual per iteration with and without noise.

## Primary reading

- **Irani & Peleg** (CVGIP: Graphical Models and Image Processing 1991) — [*Improving resolution by image registration*](https://www.cse.unr.edu/~bebis/CS791E/FinalPresPapers/ResolutionIrani.pdf)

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
