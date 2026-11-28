---
description: "How do we inject LR information into a multimodal diffusion transformer?"
status: planned
---

# DiT4SR: taming a diffusion transformer

**Guiding question.** How do we inject LR information into a multimodal diffusion transformer?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [42. Diffusion transformers & control](index.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- Feeding LR tokens into the joint attention of a pretrained diffusion transformer.
- Cross-stream convolutions to strengthen local information.

## Primary reading

- **Duan et al.** (ICCV 2025) — [*DiT4SR: Taming Diffusion Transformer for Real-World Image Super-Resolution*](https://arxiv.org/abs/2503.23580)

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
