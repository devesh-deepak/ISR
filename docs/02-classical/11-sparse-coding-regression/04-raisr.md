---
description: "How did learned filters reach phone users before deep SR could run on phones?"
status: planned
---

# RAISR: rapid and accurate image super-resolution

**Guiding question.** How did learned filters reach phone users before deep SR could run on phones?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [11.2 ANR & A+](02-anr-aplus.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Hashing patches by gradient angle, strength, and coherence.
- Learning one small filter per hash bucket by least squares.
- Census-transform blending to suppress artifacts, and deployment considerations.

## Primary reading

- **Romano et al.** (IEEE TCI 2017) — [*RAISR: Rapid and Accurate Image Super Resolution*](https://arxiv.org/abs/1606.01299)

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
