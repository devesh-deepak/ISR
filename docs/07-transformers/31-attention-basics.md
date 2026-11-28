---
description: "What is self-attention, and how do we make it work on images with millions of pixels?"
status: planned
---

# Attention from image patches up

**Guiding question.** What is self-attention, and how do we make it work on images with millions of pixels?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [19. Attention inside CNNs](../04-cnn-architectures/19-attention-cnns/index.md)

## Learning goals

- Teach tokens, queries, keys, values, self-attention, multi-head attention, position information, layer normalization, and residual blocks.
- Connect image features to tokens and reconstructed pixels. Restoration designs keep full spatial resolution instead of coarse patch tokens.
- Compare global attention with windowed attention: long-range interactions versus quadratic cost on large images.
- The Vision Transformer and Swin Transformer as general backbones; relative position bias.

## Lab

- Implement single-head self-attention on a 16 × 16 feature map, then count FLOPs for global attention versus 8 × 8 windows at 256 × 256.

## Primary reading

- **Vaswani et al.** (NeurIPS 2017) — [*Attention Is All You Need*](https://arxiv.org/abs/1706.03762)
- **Dosovitskiy et al.** (ICLR 2021) — [*An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale*](https://arxiv.org/abs/2010.11929)
- **Liu et al.** (ICCV 2021) — [*Swin Transformer: Hierarchical Vision Transformer using Shifted Windows*](https://arxiv.org/abs/2103.14030)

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
