---
description: "Can the network search the whole image for similar patches, as Glasner et al. did by hand?"
status: planned
---

# Non-local and cross-scale attention

**Guiding question.** Can the network search the whole image for similar patches, as Glasner et al. did by hand?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [19. Attention inside CNNs](index.md) · [10.3 Internal self-similarity](../../02-classical/10-example-based/03-self-similarity.md)
    - **Where the detail comes from:** Internal recurrence: similar patches inside the input image itself.

## Learning goals

- Non-local operations: every position attends to every other position.
- Cross-scale non-local attention as learned internal patch recurrence.
- Non-local sparse attention: hashing to make it affordable.
- This chapter is the bridge to the transformers of Part VII.

## Primary reading

- **Mei et al.** (CVPR 2020) — [*Image Super-Resolution with Cross-Scale Non-Local Attention and Exhaustive Self-Exemplars Mining*](https://arxiv.org/abs/2006.01424)
- **Mei, Fan & Zhou** (CVPR 2021) — [*Image super-resolution with non-local sparse attention*](https://openaccess.thecvf.com/content/CVPR2021/html/Mei_Image_Super-Resolution_With_Non-Local_Sparse_Attention_CVPR_2021_paper.html)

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
