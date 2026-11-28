---
description: "Can recognizing what is in the image help restore it?"
status: planned
---

# Semantic guidance: PASD and SeeSR

**Guiding question.** Can recognizing what is in the image help restore it?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [40. Text-to-image priors](index.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- Pixel-aware cross-attention and high-level information extraction (PASD).
- Degradation-aware prompt extraction with tag-style prompts (SeeSR).
- When semantic guidance helps, and when it invents the wrong content.

## Primary reading

- **Yang et al.** (ECCV 2024) — [*Pixel-Aware Stable Diffusion for Realistic Image Super-resolution and Personalized Stylization*](https://arxiv.org/abs/2308.14469)
- **Wu et al.** (CVPR 2024) — [*SeeSR: Towards Semantics-Aware Real-World Image Super-Resolution*](https://arxiv.org/abs/2311.16518)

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
