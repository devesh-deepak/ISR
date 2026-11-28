---
description: "Can a discriminator teach a generator what real high-frequency detail looks like?"
status: planned
---

# SRGAN: photo-realistic SR with a GAN

**Guiding question.** Can a discriminator teach a generator what real high-frequency detail looks like?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [26.1 Perceptual & texture losses](01-perceptual-loss.md) · [18.1 SRResNet](../../04-cnn-architectures/18-residual-dense/01-srresnet.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- The SRResNet generator, the discriminator, and the combined VGG and adversarial loss.
- Mean opinion score (MOS) testing instead of PSNR.
- Typical artifacts and training instability.

## Primary reading

- **Ledig et al.** (CVPR 2017) — [*Photo-Realistic Single Image Super-Resolution Using a Generative Adversarial Network*](https://openaccess.thecvf.com/content_cvpr_2017/html/Ledig_Photo-Realistic_Single_Image_CVPR_2017_paper.html)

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
