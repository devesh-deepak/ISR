---
description: "If we know or can estimate the kernel and noise level, how do we tell the network?"
status: planned
---

# SRMD: conditioning on the degradation

**Guiding question.** If we know or can estimate the kernel and noise level, how do we tell the network?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [27. Blind SR](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Degradation maps: kernel PCA codes and the noise level, stretched to image size and concatenated with the input.
- One network for many degradations; non-blind SR as a building block for blind SR.

## Primary reading

- **Zhang et al.** (CVPR 2018) — [*Learning a Single Convolutional Super-Resolution Network for Multiple Degradations*](https://arxiv.org/abs/1712.06116)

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
