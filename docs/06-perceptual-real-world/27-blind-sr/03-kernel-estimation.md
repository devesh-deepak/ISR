---
description: "Can we recover the blur kernel from the LR image itself?"
status: planned
---

# Estimating the kernel: KernelGAN, IKC, and DAN

**Guiding question.** Can we recover the blur kernel from the LR image itself?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [27.2 ZSSR](02-zssr.md)
    - **Where the detail comes from:** Internal recurrence: similar patches inside the input image itself.

## Learning goals

- KernelGAN: an internal GAN that finds the downscaling kernel which preserves patch statistics across scales.
- IKC: iterative kernel correction between an SR network and a kernel predictor.
- DAN: unfolding the alternating optimization of kernel and image into one network.

## Primary reading

- **Bell-Kligler et al.** (NeurIPS 2019) — [*Blind Super-Resolution Kernel Estimation using an Internal-GAN*](https://arxiv.org/abs/1909.06581)
- **Gu et al.** (CVPR 2019) — [*Blind Super-Resolution With Iterative Kernel Correction*](https://arxiv.org/abs/1904.03377)
- **Luo et al.** (NeurIPS 2020) — [*Unfolding the Alternating Optimization for Blind Super Resolution*](https://arxiv.org/abs/2010.02631)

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
