---
description: "Can an unconditional diffusion model solve SR without ever being trained for SR?"
status: planned
---

# Training-free diffusion for inverse problems

**Guiding question.** Can an unconditional diffusion model solve SR without ever being trained for SR?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [37. Diffusion models from scratch](../37-diffusion-basics.md) · [4. The inverse problem & taxonomy](../../01-image-formation/04-inverse-problem.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.
    - **Era:** 2021–2023

## Pages in this chapter

<!-- progress:here -->

## Learning goals

- Combine a pretrained unconditional prior with the known degradation operator $A$: posterior sampling without SR training.
- Connect back to the null space (Chapter 4) and to data consistency (Chapter 8).
- Strengths (any linear operator, no retraining) and weaknesses (known operator required, slow, sensitive to noise).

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
