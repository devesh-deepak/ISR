---
description: "Can a dictionary of learned HR feature 'words' replace hallucinated texture?"
status: planned
---

# Codebook priors: FeMaSR and VQ-based restoration

**Guiding question.** Can a dictionary of learned HR feature 'words' replace hallucinated texture?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [30. Generative priors before diffusion](index.md)
    - **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

## Learning goals

- Vector-quantized (VQGAN) codebooks learned from HR images.
- FeMaSR: matching degraded features to HR codebook entries.
- Links to codebook-based face restoration (Chapter 46).

## Primary reading

- **Chen et al.** (ACM MM 2022) — [*Real-World Blind Super-Resolution via Feature Matching with Implicit High-Resolution Priors*](https://arxiv.org/abs/2202.13142)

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
