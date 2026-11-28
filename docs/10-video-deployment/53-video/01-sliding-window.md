---
description: "How do we align a few neighboring frames to the center frame?"
status: planned
---

# Sliding-window VSR: VESPCN, TOFlow, TDAN, and EDVR

**Guiding question.** How do we align a few neighboring frames to the center frame?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [53. Video SR](index.md)
    - **Where the detail comes from:** Neighboring video frames, aligned over time.

## Learning goals

- Explicit motion compensation with optical flow (VESPCN) and task-oriented flow (TOFlow).
- Deformable alignment in feature space (TDAN).
- Pyramid, cascading, and deformable alignment with temporal–spatial attention (EDVR, NTIRE 2019 winner).

## Primary reading

- **Caballero et al.** (CVPR 2017) — [*Real-Time Video Super-Resolution with Spatio-Temporal Networks and Motion Compensation*](https://arxiv.org/abs/1611.05250)
- **Xue et al.** (IJCV 2019) — [*Video Enhancement with Task-Oriented Flow*](https://arxiv.org/abs/1711.09078)
- **Tian et al.** (CVPR 2020) — [*TDAN: Temporally Deformable Alignment Network for Video Super-Resolution*](https://arxiv.org/abs/1812.02898)
- **Wang et al.** (CVPRW 2019) — [*EDVR: Video Restoration with Enhanced Deformable Convolutional Networks*](https://arxiv.org/abs/1905.02716)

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
