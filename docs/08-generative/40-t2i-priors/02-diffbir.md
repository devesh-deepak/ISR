---
description: "Should we clean the image first and generate detail second?"
status: planned
---

# DiffBIR: degradation removal, then generation

**Guiding question.** Should we clean the image first and generate detail second?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [40. Text-to-image priors](index.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- Two stages: a restoration module removes degradations, then a diffusion module (IRControlNet) generates detail.
- Region-adaptive restoration guidance to balance quality and fidelity.

## Primary reading

- **Lin et al.** (ECCV 2024) — [*DiffBIR: Towards Blind Image Restoration with Generative Diffusion Prior*](https://arxiv.org/abs/2308.15070)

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
