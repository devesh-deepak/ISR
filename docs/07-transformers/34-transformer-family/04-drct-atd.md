---
description: "Can dense connections or a learned token dictionary push transformers further?"
status: planned
---

# DRCT and ATD

**Guiding question.** Can dense connections or a learned token dictionary push transformers further?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [34. The SR transformer family](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- DRCT: dense residual connections against the information bottleneck in deep Swin stacks.
- ATD: an adaptive token dictionary that gives each token context beyond its window.

## Primary reading

- **Hsu et al.** (CVPRW 2024) — [*DRCT: Saving Image Super-resolution away from Information Bottleneck*](https://arxiv.org/abs/2404.00722)
- **Zhang et al.** (CVPR 2024) — [*Transcending the Limit of Local Window: Advanced Super-Resolution Transformer with Adaptive Token Dictionary*](https://arxiv.org/abs/2401.08209)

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
