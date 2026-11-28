---
description: "Which convolutional building blocks appear in every SR network, and why?"
status: planned
---

# The CNN concepts that SR uses

**Guiding question.** Which convolutional building blocks appear in every SR network, and why?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [12. Neural networks in one chapter](12-neural-networks.md)

## Learning goals

- Convolution as a learned spatial filter, feature maps, channels, activation functions (ReLU, PReLU, LeakyReLU, GELU), stride, padding, and receptive field.
- Parameter counts and FLOPs or MACs. The difference between theoretical and effective receptive field.
- Skip connections and residual learning.
- Normalization layers, and why many SR networks remove batch normalization.
- Padding modes and border artifacts.

## Lab

- Trace the tensor shapes of a small SR network on a single image patch. Count its parameters and MACs by hand, then check with a profiler.

## Primary reading

- **Dumoulin & Visin** (2016) — [*A guide to convolution arithmetic for deep learning*](https://arxiv.org/abs/1603.07285)
- **He et al.** (CVPR 2016) — [*Deep Residual Learning for Image Recognition*](https://arxiv.org/abs/1512.03385)
- **Luo et al.** (NeurIPS 2016) — [*Understanding the Effective Receptive Field in Deep Convolutional Neural Networks*](https://arxiv.org/abs/1701.04128)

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
