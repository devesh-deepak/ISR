---
description: "How can windows grow larger, or hierarchies be modeled explicitly, without exploding cost?"
status: planned
---

# SRFormer and GRL

**Guiding question.** How can windows grow larger, or hierarchies be modeled explicitly, without exploding cost?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [34. The SR transformer family](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Permuted self-attention: trade channels for larger windows (SRFormer).
- Explicit modeling of global, regional, and local image hierarchies (GRL).

## Primary reading

- **Zhou et al.** (ICCV 2023) — [*SRFormerV2: Taking a Closer Look at Permuted Self-Attention for Image Super-Resolution*](https://arxiv.org/abs/2303.09735)
- **Li et al.** (CVPR 2023) — [*Efficient and Explicit Modelling of Image Hierarchies for Image Restoration*](https://arxiv.org/abs/2303.00748)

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
