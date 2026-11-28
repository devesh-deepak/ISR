---
description: "How can a model that only learns to remove a little noise generate a whole image?"
status: planned
---

# Diffusion models from scratch

**Guiding question.** How can a model that only learns to remove a little noise generate a whole image?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [12. Neural networks in one chapter](../03-dl-foundations/12-neural-networks.md)

## Learning goals

- Forward noise addition and the learned denoising (reverse) process.
- The DDPM training objective (noise prediction) and its link to score matching.
- Sampling: ancestral DDPM sampling, deterministic DDIM, and why the number of steps matters.
- Conditioning: concatenation, cross-attention, classifier-free guidance, and ControlNet-style adapters.
- Latent diffusion in a VAE latent space, and flow matching and rectified flow in brief.

## Lab

- Train a tiny DDPM on 32 × 32 patches; visualize the forward process and samples at different step counts.

## Primary reading

- **Ho et al.** (NeurIPS 2020) — [*Denoising Diffusion Probabilistic Models*](https://arxiv.org/abs/2006.11239)
- **Song et al.** (ICLR 2021) — [*Denoising Diffusion Implicit Models*](https://arxiv.org/abs/2010.02502)
- **Song et al.** (ICLR 2021) — [*Score-Based Generative Modeling through Stochastic Differential Equations*](https://arxiv.org/abs/2011.13456)
- **Rombach et al.** (CVPR 2022) — [*High-Resolution Image Synthesis with Latent Diffusion Models*](https://arxiv.org/abs/2112.10752)
- **Lipman et al.** (ICLR 2023) — [*Flow Matching for Generative Modeling*](https://arxiv.org/abs/2210.02747)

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
