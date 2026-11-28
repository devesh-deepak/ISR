---
description: "Which parts of the classical burst pipeline should be learned?"
status: planned
---

# Deep burst SR: DBSR, BIPNet, and Burstormer

**Guiding question.** Which parts of the classical burst pipeline should be learned?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [52.1 Handheld multi-frame SR](01-handheld.md)
    - **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.

## Learning goals

- DBSR: learned flow-based alignment and attention-based fusion on RAW bursts.
- Deep reparametrization of the MAP objective, and end-to-end learning with Lucas–Kanade alignment.
- BIPNet and Burstormer: pseudo-burst features and transformer fusion.

## Primary reading

- **Bhat, Danelljan, Van Gool & Timofte** (CVPR 2021) — [*Deep burst super-resolution*](https://openaccess.thecvf.com/content/CVPR2021/html/Bhat_Deep_Burst_Super-Resolution_CVPR_2021_paper.html)
- **Bhat et al.** (ICCV 2021) — [*Deep Reparametrization of Multi-Frame Super-Resolution and Denoising*](https://arxiv.org/abs/2108.08286)
- **Lecouat et al.** (ICCV 2021) — [*Lucas-Kanade Reloaded: End-to-End Super-Resolution from Raw Image Bursts*](https://arxiv.org/abs/2104.06191)
- **Dudhane et al.** (CVPR 2022) — [*Burst Image Restoration and Enhancement*](https://arxiv.org/abs/2110.03680)
- **Dudhane et al.** (CVPR 2023) — [*Burstormer: Burst Image Restoration and Enhancement Transformer*](https://arxiv.org/abs/2304.01194)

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
