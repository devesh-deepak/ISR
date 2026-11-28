---
description: "Should a network upsample at the start, at the end, gradually, or back and forth?"
status: planned
---

# Where and how upsampling happens

**Guiding question.** Should a network upsample at the start, at the end, gradually, or back and forth?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [13. CNN concepts SR uses](13-cnn-concepts.md) · [5. Interpolation](../02-classical/05-interpolation/index.md)

## Learning goals

- Compare pre-upsampling, late upsampling, progressive upsampling, and iterative up/down projection, and their cost on the LR versus HR grid.
- Resize-and-convolve, transposed convolution, learned subpixel convolution (PixelShuffle), and a skip from an upsampled LR input.
- Draw the PixelShuffle transformation from $Cr^2 \times H \times W$ to $C \times rH \times rW$.
- Checkerboard and periodic artifacts, ICNR initialization, and boundary effects.

## Lab

- Implement PixelShuffle with reshape and permute and check it against PyTorch. Visualize checkerboard artifacts from a randomly initialized transposed convolution.

## Primary reading

- **Odena, Dumoulin & Olah** (Distill 2016) — [*Deconvolution and checkerboard artifacts*](https://distill.pub/2016/deconv-checkerboard/)
- **Aitken et al.** (2017) — [*Checkerboard artifact free sub-pixel convolution: A note on sub-pixel convolution, resize convolution and convolution resize*](https://arxiv.org/abs/1707.02937)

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
