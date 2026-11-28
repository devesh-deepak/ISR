---
description: "Can a pretrained Stable Diffusion start from the LR latent and finish in one step?"
status: planned
---

# OSEDiff: one-step effective diffusion

**Guiding question.** Can a pretrained Stable Diffusion start from the LR latent and finish in one step?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [41. Fewer steps](index.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- Start from the LR image's latent instead of random noise.
- LoRA fine-tuning with variational score distillation as a regularizer.
- Speed and quality compared with multi-step methods.

## Primary reading

- **Wu et al.** (NeurIPS 2024) — [*One-step effective diffusion network for real-world image super-resolution*](https://papers.nips.cc/paper_files/paper/2024/hash/a8223b0ad64007423ffb308b0dd92298-Abstract-Conference.html)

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
