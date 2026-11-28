---
description: "How do we keep diffusion's realism without paying for tens to hundreds of network evaluations?"
status: planned
---

# Fast diffusion SR: from many steps to one

**Guiding question.** How do we keep diffusion's realism without paying for tens to hundreds of network evaluations?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [40. Text-to-image priors](../40-t2i-priors/index.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.
    - **Era:** 2023–2025

## Pages in this chapter

<!-- progress:here -->

## Learning goals

- Why step count dominates cost: latency per step versus total steps.
- Shortening the chain (residual shifting), inversion, and distillation.
- Teacher–student distillation: progressive, consistency, adversarial, and score-based (variational and target score distillation).
- How speed, realism, and fidelity are evaluated together.

## Primary reading

- **Song et al.** (ICML 2023) — [*Consistency Models*](https://arxiv.org/abs/2303.01469)
- **Sauer et al.** (ECCV 2024) — [*Adversarial Diffusion Distillation*](https://arxiv.org/abs/2311.17042)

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
