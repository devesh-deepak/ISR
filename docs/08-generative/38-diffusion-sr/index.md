---
description: "How do we condition a diffusion model on the LR image?"
status: planned
---

# Conditional diffusion for SR

**Guiding question.** How do we condition a diffusion model on the LR image?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [37. Diffusion models from scratch](../37-diffusion-basics.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.
    - **Era:** 2021–2022

## Pages in this chapter

<!-- progress:here -->

## Learning goals

- Compare likelihood or posterior intuition, image-space versus latent-space processing, computation per step, total steps, and fidelity to the observed input.
- Explain why changing the seed can yield different plausible textures, and what that means for trust.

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
