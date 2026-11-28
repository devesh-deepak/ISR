---
description: "When the goal is reading rather than looking, what should SR optimize?"
status: planned
---

# Text and document SR

**Guiding question.** When the goal is reading rather than looking, what should SR optimize?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [24. A reproducible protocol](../05-evaluation/24-protocol.md)

## Learning goals

- Scene-text SR with real LR–HR pairs (TextZoom, TSRN) and text-aware attention (TATT).
- Document scans: stroke width, binarization, and the resolution OCR needs.
- Connect SR to downstream OCR. For text, include character error rate (CER).
- The special danger of hallucinated characters: a plausible wrong digit is worse than a blurry one.

## Primary reading

- **Wang et al.** (ECCV 2020) — [*Scene Text Image Super-Resolution in the Wild*](https://arxiv.org/abs/2005.03341)
- **Ma et al.** (CVPR 2022) — [*A Text Attention Network for Spatial Deformation Robust Scene Text Image Super-resolution*](https://arxiv.org/abs/2203.09388)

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
