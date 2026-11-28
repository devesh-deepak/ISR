---
description: "Can a small network predict the upsampling filter weights for any scale?"
status: planned
---

# Scale-conditioned upsampling: Meta-SR and ArbSR

**Guiding question.** Can a small network predict the upsampling filter weights for any scale?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [44. Arbitrary-scale SR](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- The meta-upscale module: predict filter weights from the relative position and the scale.
- ArbSR: scale-aware convolutions and asymmetric (different horizontal and vertical) scales.

## Primary reading

- **Hu et al.** (CVPR 2019) — [*Meta-SR: A Magnification-Arbitrary Network for Super-Resolution*](https://arxiv.org/abs/1903.00875)
- **Wang et al.** (ICCV 2021) — [*Learning A Single Network for Scale-Arbitrary Super-Resolution*](https://arxiv.org/abs/2004.03791)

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
