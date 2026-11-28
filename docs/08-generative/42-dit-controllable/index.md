---
description: "What changes when the denoiser is a transformer, and how do we give users a fidelity dial?"
status: planned
---

# Diffusion transformers and controllable fidelity

**Guiding question.** What changes when the denoiser is a transformer, and how do we give users a fidelity dial?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [41. Fewer steps](../41-fast-diffusion/index.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.
    - **Era:** 2025–2026

## Pages in this chapter

<!-- progress:here -->

## Learning goals

- Diffusion transformers (DiT) and multimodal DiT priors as SR backbones.
- Introduce semantic conditioning, restoration strength, and data consistency as independent choices.
- Explain how to log generation settings and compare outputs under controlled conditions.

## Lab

- Generate alternatives with different seeds or strength settings. Compare tiny text and fine lines against the source and a paired reference where available.

## Primary reading

- **Peebles & Xie** (ICCV 2023) — [*Scalable Diffusion Models with Transformers*](https://arxiv.org/abs/2212.09748)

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
