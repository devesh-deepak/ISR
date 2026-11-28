---
description: "How can one model upscale by ×1.5, ×3.2, or ×7 without retraining?"
status: planned
---

# Continuous and arbitrary-scale SR

**Guiding question.** How can one model upscale by ×1.5, ×3.2, or ×7 without retraining?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [15. Where & how to upsample](../../03-dl-foundations/15-upsampling-layers.md) · [18. Residual & dense backbones](../../04-cnn-architectures/18-residual-dense/index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.
    - **Era:** 2019–2025

## Pages in this chapter

<!-- progress:here -->

## Learning goals

- Explain why a fixed ×2 or ×4 head operates on a predetermined output grid.
- Introduce scale-conditioned upsampling and querying a continuous coordinate-based representation at arbitrary output locations.
- Local features, relative coordinates, cell size, and the handling of unseen scales.

## Lab

- Query ×1.5, ×2, ×3.2, and ×4 from one model and compare with a fixed-scale method plus a resizing step.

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
