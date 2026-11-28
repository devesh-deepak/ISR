---
description: "Can we learn SR from LR photos and unrelated HR photos?"
status: planned
---

# Unpaired and unsupervised real-world SR

**Guiding question.** Can we learn SR from LR photos and unrelated HR photos?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [29. Other formulations](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Learn the degradation first with a GAN, then train SR on the generated pairs.
- Cycle consistency: CinCGAN.
- Frequency separation for real-world SR, and unsupervised learning of the degradation.

## Primary reading

- **Bulat et al.** (ECCV 2018) — [*To learn image super-resolution, use a GAN to learn how to do image degradation first*](https://arxiv.org/abs/1807.11458)
- **Yuan et al.** (CVPRW 2018) — [*Unsupervised Image Super-Resolution using Cycle-in-Cycle Generative Adversarial Networks*](https://arxiv.org/abs/1809.00437)
- **Fritsche et al.** (ICCVW 2019) — [*Frequency Separation for Real-World Super-Resolution*](https://arxiv.org/abs/1911.07850)
- **Lugmayr et al.** (ICCVW 2019) — [*Unsupervised Learning for Real-World Super-Resolution*](https://arxiv.org/abs/1909.09629)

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
