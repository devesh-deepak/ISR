---
description: "Can we train a rich multi-branch block and deploy it as a single convolution?"
status: planned
---

# Structural re-parameterization for mobile SR

**Guiding question.** Can we train a rich multi-branch block and deploy it as a single convolution?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [21. Lightweight & mobile SR](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Merging parallel linear branches into one kernel after training.
- The edge-oriented convolution block (ECBSR) for real-time mobile SR.
- Quantization-friendliness and the Mobile AI challenges.

## Primary reading

- **Zhang, Zeng & Zhang** (ACM MM 2021) — [*Edge-oriented convolution block for real-time super resolution on mobile devices*](https://doi.org/10.1145/3474085.3475291)
- **Ignatov et al.** (CVPRW 2021) — [*Real-Time Quantized Image Super-Resolution on Mobile NPUs, Mobile AI 2021 Challenge: Report*](https://arxiv.org/abs/2105.07825)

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
