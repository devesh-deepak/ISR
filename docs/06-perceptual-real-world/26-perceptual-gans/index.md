---
description: "Can we train a network to produce detail that looks real, even when it is not exactly the ground truth?"
status: planned
---

# Perceptual losses and GANs

**Guiding question.** Can we train a network to produce detail that looks real, even when it is not exactly the ground truth?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [25. Why PSNR-optimal looks blurry](../25-perception-distortion.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.
    - **Era:** 2016–2022

## Pages in this chapter

<!-- progress:here -->

## Learning goals

- Feature-space (perceptual) losses and adversarial losses: what each one pushes the generator toward.
- Explain the generator and discriminator, adversarial training basics, and instabilities.
- Network interpolation: blending a PSNR-oriented and a GAN-trained model.

## Lab

- Compare a fidelity-oriented CNN and a GAN-based model on the same brick, hair, and printed-text crops. Mark details corresponding to the reference and plausible additions.

## Primary reading

- **Goodfellow et al.** (NeurIPS 2014) — [*Generative Adversarial Networks*](https://arxiv.org/abs/1406.2661)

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
