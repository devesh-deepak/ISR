---
description: "Can a pretrained generator act as the prior that fills in missing detail?"
status: planned
---

# Generative priors before diffusion

**Guiding question.** Can a pretrained generator act as the prior that fills in missing detail?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [26. Perceptual losses & GANs](../26-perceptual-gans/index.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.
    - **Era:** 2020–2022

## Pages in this chapter

<!-- progress:here -->

## Learning goals

- Use a pretrained GAN or a vector-quantized codebook as the image prior.
- Explore the set of HR images that are consistent with one LR input (explorable SR).
- Bias and identity risks when the prior dominates the evidence.

## Primary reading

- **Bahat & Michaeli** (CVPR 2020) — [*Explorable Super Resolution*](https://arxiv.org/abs/1912.01839)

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
