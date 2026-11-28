---
description: "How do we synthesize training data that looks like the messy images people actually have?"
status: planned
---

# Modeling real-world degradations

**Guiding question.** How do we synthesize training data that looks like the messy images people actually have?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [27. Blind SR](../27-blind-sr/index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.
    - **Era:** 2020–2021

## Pages in this chapter

<!-- progress:here -->

## Learning goals

- Cover blur families, resize kernels, sensor and processed-image noise, JPEG compression, repeated resizing, ringing, and nonlinear camera processing.
- Explain why the training degradation distribution affects performance on real images: the synthetic-to-real gap.

## Lab

- Design a simple synthetic degradation generator, then compare its outputs with sampled real degraded images. Include ×2, ×4, and compound failure examples.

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
