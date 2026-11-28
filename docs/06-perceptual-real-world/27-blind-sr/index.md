---
description: "What if we don't know the blur kernel or the noise that produced the LR image?"
status: planned
---

# Blind SR: estimating or adapting to the degradation

**Guiding question.** What if we don't know the blur kernel or the noise that produced the LR image?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [3. The forward degradation model](../../01-image-formation/03-degradation-model.md) · [18. Residual & dense backbones](../../04-cnn-architectures/18-residual-dense/index.md)
    - **Era:** 2018–2022

## Pages in this chapter

<!-- progress:here -->

## Learning goals

- Contrast supplying an estimated kernel or degradation condition to a network with training over many degradations and adapting to each test image.
- Why a bicubic-trained model fails on a slightly different blur (degradation mismatch).

## Lab

- Degrade a test image with unseen blur, then compare a bicubic-trained model, a degradation-conditioned model, and a self-adapting approach where feasible.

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
