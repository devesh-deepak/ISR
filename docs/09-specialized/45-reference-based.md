---
description: "If we have a related high-resolution photo, how do we borrow its detail safely?"
status: planned
---

# Reference-based SR

**Guiding question.** If we have a related high-resolution photo, how do we borrow its detail safely?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [10. Example-based SR](../02-classical/10-example-based/index.md) · [19.3 Non-local attention](../04-cnn-architectures/19-attention-cnns/03-non-local.md)
    - **Where the detail comes from:** A separate high-resolution reference image with related content.
    - **Era:** 2018–2022

## Learning goals

- Compare a retrieved or supplied HR reference with internal examples.
- Explain correspondence, feature transfer, and the risk of copying incorrect detail.
- CrossNet (flow-based warping), SRNTT (neural texture transfer and the CUFED5 benchmark), TTSR (texture transformer), MASA-SR, C2-Matching, and DATSR.
- Practical settings: dual-camera phones (wide and telephoto), video key frames, and photo collections.

## Primary reading

- **Zheng et al.** (ECCV 2018) — [*CrossNet: An End-to-end Reference-based Super Resolution Network using Cross-scale Warping*](https://arxiv.org/abs/1807.10547)
- **Zhang et al.** (CVPR 2019) — [*Image Super-Resolution by Neural Texture Transfer*](https://arxiv.org/abs/1903.00834)
- **Yang et al.** (CVPR 2020) — [*Learning Texture Transformer Network for Image Super-Resolution*](https://arxiv.org/abs/2006.04139)
- **Jiang et al.** (CVPR 2021) — [*Robust Reference-based Super-Resolution via C2-Matching*](https://arxiv.org/abs/2106.01863)
- **Cao et al.** (ECCV 2022) — [*Reference-based Image Super-Resolution with Deformable Attention Transformer*](https://arxiv.org/abs/2207.11938)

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
