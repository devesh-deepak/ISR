---
description: "Can a linear-time sequence model replace attention for restoration?"
status: planned
---

# State-space models: MambaIR and beyond

**Guiding question.** Can a linear-time sequence model replace attention for restoration?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [31. Attention from first principles](31-attention-basics.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.
    - **Era:** 2024–2025

## Learning goals

- State-space models in brief: from S4 to Mamba's selective scan with linear complexity.
- Use MambaIR and MambaIRv2 to introduce the scan order of spatial features and alternate ways to model long-range dependencies.
- The causality problem of 1D scans over 2D images, and MambaIRv2's attentive state space.
- Compare with windowed attention in accuracy, memory, and runtime.

## Primary reading

- **Gu & Dao** (COLM 2024) — [*Mamba: Linear-Time Sequence Modeling with Selective State Spaces*](https://arxiv.org/abs/2312.00752)
- **Guo et al.** (ECCV 2024) — [*MambaIR: A Simple Baseline for Image Restoration with State-Space Model*](https://arxiv.org/abs/2402.15648)
- **Guo et al.** (CVPR 2025) — [*MambaIRv2: attentive state space restoration*](https://openaccess.thecvf.com/content/CVPR2025/html/Guo_MambaIRv2_Attentive_State_Space_Restoration_CVPR_2025_paper.html)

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
