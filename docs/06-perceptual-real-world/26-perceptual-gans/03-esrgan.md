---
description: "Which architectural and training changes made GAN-based SR sharper and more stable?"
status: planned
---

# ESRGAN: enhanced SRGAN

**Guiding question.** Which architectural and training changes made GAN-based SR sharper and more stable?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [26.2 SRGAN](02-srgan.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- Residual-in-residual dense blocks (RRDB) without batch normalization.
- The relativistic discriminator.
- Perceptual loss on features before activation.
- Network interpolation to trade fidelity against realism, and the PIRM 2018 win.

## Primary reading

- **Wang et al.** (ECCVW 2018) — [*ESRGAN: enhanced super-resolution generative adversarial networks*](https://openaccess.thecvf.com/content_eccv_2018_workshops/w25/html/Wang_ESRGAN_Enhanced_Super-Resolution_Generative_Adversarial_Networks_ECCVW_2018_paper.html)
- **Jolicoeur-Martineau** (ICLR 2019) — [*The relativistic discriminator: a key element missing from standard GAN*](https://arxiv.org/abs/1807.00734)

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
