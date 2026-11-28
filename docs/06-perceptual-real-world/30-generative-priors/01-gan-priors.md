---
description: "Can we search a GAN's latent space for an HR image that downsamples to our input?"
status: planned
---

# GAN priors: PULSE and GLEAN

**Guiding question.** Can we search a GAN's latent space for an HR image that downsamples to our input?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [30. Generative priors before diffusion](index.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- PULSE: latent-space search in StyleGAN for downscaling-consistent faces.
- The 2020 bias controversy: what PULSE's outputs revealed about dataset and prior bias.
- GLEAN: a generative latent bank that feeds StyleGAN features into an encoder–decoder.

## Primary reading

- **Menon et al.** (CVPR 2020) — [*PULSE: Self-Supervised Photo Upsampling via Latent Space Exploration of Generative Models*](https://arxiv.org/abs/2003.03808)
- **Chan et al.** (CVPR 2021) — [*GLEAN: Generative Latent Bank for Large-Factor Image Super-Resolution*](https://arxiv.org/abs/2012.00739)

<!--
WRITING SCAFFOLD (invisible on the website)
1. When you start this page, change `status: planned` to `status: draft` in the front matter.
2. Move the sections you need above this comment and fill them in. Delete the ones you don't need.
3. When the page is finished, set `status: done` and add an entry to the study log.

## Why it matters

## The idea in plain language

## How it works
Inputs and outputs, assumptions, processing flow. Equations or tensor shapes.

## Worked example

## Minimal code

## Strengths and failure modes

## Quick check
1.
2.
3.

## Where does the detail come from?

## Notes and open questions
-->
