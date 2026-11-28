---
description: "Does large-scale pretraining help low-level vision the way it helps language?"
status: planned
---

# IPT: the pre-trained image processing transformer

**Guiding question.** Does large-scale pretraining help low-level vision the way it helps language?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [32. IPT & SwinIR](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Pretraining on corrupted ImageNet images for low-level image processing, then task adaptation.
- Multiple heads and tails around a shared transformer body: a general restoration backbone versus an SR output head.
- Contrastive learning for generalization, and the data and compute cost.

## Primary reading

- **Chen et al.** (CVPR 2021) — [*Pre-trained image processing transformer*](https://openaccess.thecvf.com/content/CVPR2021/html/Chen_Pre-Trained_Image_Processing_Transformer_CVPR_2021_paper.html)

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
