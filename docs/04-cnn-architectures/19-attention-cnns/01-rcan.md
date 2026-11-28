---
description: "How do you train a 400-layer SR network, and which channels should it trust?"
status: planned
---

# RCAN: residual channel attention networks

**Guiding question.** How do you train a 400-layer SR network, and which channels should it trust?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [19. Attention inside CNNs](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Residual-in-residual structure: residual groups with long and short skip connections.
- Channel attention (squeeze-and-excitation) to reweight feature channels.
- Why very deep networks help most at ×4 and ×8.

## Primary reading

- **Zhang et al.** (ECCV 2018) — [*Image super-resolution using very deep residual channel attention networks*](https://www.ecva.net/papers/eccv_2018/papers_ECCV/html/Yulun_Zhang_Image_Super-Resolution_Using_ECCV_2018_paper.php)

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
