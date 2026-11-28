---
description: "How do we use neighboring frames without introducing flicker or ghosts?"
status: planned
---

# Video super-resolution

**Guiding question.** How do we use neighboring frames without introducing flicker or ghosts?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [52. Burst & multi-frame SR](../52-burst/index.md)
    - **Where the detail comes from:** Neighboring video frames, aligned over time.
    - **Era:** 2017–2025

## Pages in this chapter

<!-- progress:here -->

## Learning goals

- Explain alignment, propagation, recurrent or attention-based fusion, causality, and temporal coherence.
- Evaluate flicker, motion boundaries, scene cuts, latency, and streaming memory alongside per-frame quality.
- Datasets and temporal metrics: Vid4, REDS, Vimeo-90K, UDM10; tOF and tLPIPS.
- Space-time video SR as a combined task.

## Primary reading

- **Liu et al.** (Artificial Intelligence Review 2022) — [*Video Super Resolution Based on Deep Learning: A Comprehensive Survey*](https://arxiv.org/abs/2007.12928)
- **Xiang et al.** (CVPR 2020) — [*Zooming Slow-Mo: Fast and Accurate One-Stage Space-Time Video Super-Resolution*](https://arxiv.org/abs/2002.11616)

<!--
WRITING SCAFFOLD (invisible on the website)
Chapter overview pages tell the story that connects the pages listed above.
Change `status: planned` to `status: draft` when you start, and to `status: done` when finished.

## The story of this chapter

## How the methods compare
| Method | Year | Key idea | Cost | Main weakness |
|---|---|---|---|---|

## Quick check
1.
2.
-->
