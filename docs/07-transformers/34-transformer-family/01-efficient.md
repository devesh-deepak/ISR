---
description: "Can attention fit in a lightweight SR budget?"
status: planned
---

# Efficient transformers: ESRT, ELAN, and Omni-SR

**Guiding question.** Can attention fit in a lightweight SR budget?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [34. The SR transformer family](index.md) · [21. Lightweight & mobile SR](../../04-cnn-architectures/21-lightweight/index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- ESRT: a lightweight CNN backbone plus an efficient transformer.
- ELAN: grouped multi-scale self-attention with shared attention maps.
- Omni-SR: omni self-attention across spatial and channel dimensions.

## Primary reading

- **Lu et al.** (CVPRW 2022) — [*Transformer for Single Image Super-Resolution*](https://arxiv.org/abs/2108.11084)
- **Zhang et al.** (ECCV 2022) — [*Efficient Long-Range Attention Network for Image Super-resolution*](https://arxiv.org/abs/2203.06697)
- **Wang et al.** (CVPR 2023) — [*Omni Aggregation Networks for Lightweight Image Super-Resolution*](https://arxiv.org/abs/2304.10244)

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
