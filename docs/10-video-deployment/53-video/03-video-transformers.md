---
description: "Can attention handle alignment and fusion jointly across many frames?"
status: planned
---

# Video transformers: VRT and RVRT

**Guiding question.** Can attention handle alignment and fusion jointly across many frames?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [53.2 Recurrent methods](02-recurrent.md) · [31. Attention from first principles](../../07-transformers/31-attention-basics.md)
    - **Where the detail comes from:** Neighboring video frames, aligned over time.

## Learning goals

- Temporal mutual self-attention and parallel warping (VRT).
- A recurrent video restoration transformer with guided deformable attention (RVRT).

## Primary reading

- **Liang et al.** (IEEE TIP 2024) — [*VRT: A Video Restoration Transformer*](https://arxiv.org/abs/2201.12288)
- **Liang et al.** (NeurIPS 2022) — [*Recurrent Video Restoration Transformer with Guided Deformable Attention*](https://arxiv.org/abs/2206.02146)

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
