---
description: "How far can we get by only spreading the pixels we already have?"
status: planned
---

# Interpolation: the first baseline

**Guiding question.** How far can we get by only spreading the pixels we already have?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [1. Images as sampled signals](../../01-image-formation/01-images-as-signals.md) · [2. Sampling, aliasing & blur](../../01-image-formation/02-sampling-aliasing-blur.md)
    - **Where the detail comes from:** Nearby pixels of the same image. Interpolation adds no new information.

## Pages in this chapter

<!-- progress:here -->

## Learning goals

- Interpolation as convolution with a reconstruction kernel, and resizing as resampling on a new grid.
- Kernel support, separability, coordinate conventions, and boundary handling.
- Blockiness, smoothing, and ringing: the three failure modes that every kernel trades between.
- Why every SR paper still reports bicubic: a free, deterministic baseline that needs no training data.

## Lab

- Compute one bilinear pixel by hand, then produce four method outputs (nearest, bilinear, bicubic, Lanczos) from the same LR input.

## Primary reading

- **Thévenaz, Blu & Unser** (IEEE TMI 2000) — [*Interpolation revisited*](https://doi.org/10.1109/42.875199)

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
