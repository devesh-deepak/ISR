---
description: "What if we compared images in a pretrained network's feature space instead of pixel space?"
status: planned
---

# Perceptual and texture losses

**Guiding question.** What if we compared images in a pretrained network's feature space instead of pixel space?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [26. Perceptual losses & GANs](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Feature reconstruction loss with VGG features.
- Texture (Gram-matrix) loss and adversarial training in EnhanceNet.
- Which layer you match changes which detail you get.

## Primary reading

- **Johnson et al.** (ECCV 2016) — [*Perceptual Losses for Real-Time Style Transfer and Super-Resolution*](https://arxiv.org/abs/1603.08155)
- **Sajjadi et al.** (ICCV 2017) — [*EnhanceNet: Single Image Super-Resolution Through Automated Texture Synthesis*](https://arxiv.org/abs/1612.07919)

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
