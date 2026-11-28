---
description: "Can an image be stored as a function you can query at any coordinate?"
status: planned
---

# LIIF: local implicit image functions

**Guiding question.** Can an image be stored as a function you can query at any coordinate?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [44. Arbitrary-scale SR](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- An encoder produces a feature map; an MLP decodes the RGB value at any continuous coordinate.
- Feature unfolding, local ensemble, and cell decoding.
- Generalization to scales far beyond training.

## Primary reading

- **Chen, Liu & Wang** (CVPR 2021) — [*Learning continuous image representation with local implicit image function*](https://openaccess.thecvf.com/content/CVPR2021/html/Chen_Learning_Continuous_Image_Representation_With_Local_Implicit_Image_Function_CVPR_2021_paper.html)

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
