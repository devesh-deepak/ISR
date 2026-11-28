---
description: "Why do two papers report different PSNR for the same model, and how do we avoid that?"
status: planned
---

# A reproducible evaluation protocol

**Guiding question.** Why do two papers report different PSNR for the same model, and how do we avoid that?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [23. Quality metrics in depth](23-metrics.md)

## Learning goals

- Fix degradation, test splits, scale, image range, cropping or border shave, and RGB or Y-channel evaluation. Record the exact color conversion and whether PSNR is averaged across images or derived from pooled errors.
- Generate LR images the same way as the papers you compare with (usually MATLAB-style bicubic), and round and clip outputs to 8 bits before scoring.
- Inspect smooth regions, text, line patterns, faces, and repetitive textures at matching zoom. Record ringing, oversharpening, texture hallucination, and tiling seams.
- Report fidelity and perceptual measures together when both matter. Include data consistency checks, failure cases, training budget, self-ensemble use, and controlled ablations.

## Lab

- Run bicubic, SRCNN, and a stronger CNN under one metric script, then change only the protocol and explain how the reported score changes.

## Primary reading

- **Wang, Chen & Hoi** (TPAMI 2021) — [*Deep learning for image super-resolution: a survey*](https://pubmed.ncbi.nlm.nih.gov/32217470/)
- **Yang et al.** (IEEE TMM 2019) — [*Deep Learning for Single Image Super-Resolution: A Brief Review*](https://arxiv.org/abs/1808.03344)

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
