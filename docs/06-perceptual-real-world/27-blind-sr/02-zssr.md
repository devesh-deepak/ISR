---
description: "Can a network be trained on the test image alone?"
status: planned
---

# ZSSR: zero-shot super-resolution

**Guiding question.** Can a network be trained on the test image alone?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [27. Blind SR](index.md) · [10.3 Internal self-similarity](../../02-classical/10-example-based/03-self-similarity.md)
    - **Where the detail comes from:** Internal recurrence: similar patches inside the input image itself.

## Learning goals

- Use ZSSR to revisit internal patch recurrence: train an image-specific CNN on downscaled copies of the input.
- Handling a known or estimated kernel at test time.
- The cost of training at inference time, and meta-learning (MZSR) to make it fast.

## Primary reading

- **Shocher, Cohen & Irani** (CVPR 2018) — [*"Zero-shot" super-resolution using deep internal learning*](https://openaccess.thecvf.com/content_cvpr_2018/html/Shocher_Zero-Shot_Super-Resolution_Using_CVPR_2018_paper.html)
- **Soh et al.** (CVPR 2020) — [*Meta-Transfer Learning for Zero-Shot Super-Resolution*](https://arxiv.org/abs/2002.12213)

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
