---
description: "Can information propagate across the whole video instead of a short window?"
status: planned
---

# Recurrent VSR: FRVSR, RBPN, BasicVSR, and BasicVSR++

**Guiding question.** Can information propagate across the whole video instead of a short window?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [53.1 Sliding-window methods](01-sliding-window.md)
    - **Where the detail comes from:** Neighboring video frames, aligned over time.

## Learning goals

- Frame-recurrent propagation (FRVSR) and recurrent back-projection (RBPN).
- Use BasicVSR and BasicVSR++ to contrast independent frame processing with propagation across time: bidirectional propagation, flow-guided deformable alignment, and second-order grid propagation.

## Primary reading

- **Sajjadi et al.** (CVPR 2018) — [*Frame-Recurrent Video Super-Resolution*](https://arxiv.org/abs/1801.04590)
- **Haris et al.** (CVPR 2019) — [*Recurrent Back-Projection Network for Video Super-Resolution*](https://arxiv.org/abs/1903.10128)
- **Chan et al.** (CVPR 2021) — [*BasicVSR: The Search for Essential Components in Video Super-Resolution and Beyond*](https://arxiv.org/abs/2012.02181)
- **Chan et al.** (CVPR 2022) — [*BasicVSR++: improving video super-resolution with enhanced propagation and alignment*](https://openaccess.thecvf.com/content/CVPR2022/html/Chan_BasicVSR_Improving_Video_Super-Resolution_With_Enhanced_Propagation_and_Alignment_CVPR_2022_paper.html)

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
