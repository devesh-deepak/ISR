---
description: "Can we keep the physical observation model and learn only the prior?"
status: planned
---

# Plug-and-play priors and deep unfolding

**Guiding question.** Can we keep the physical observation model and learn only the prior?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [29. Other formulations](index.md) · [8.3 MAP estimation & regularization](../../02-classical/08-spatial-reconstruction/03-map-regularization.md)
    - **Where the detail comes from:** Assumptions about natural images (smoothness, sparse edges) written as a prior.

## Learning goals

- Plug-and-play: replace the proximal step of an optimizer with a learned denoiser (IRCNN, DPIR).
- Deep plug-and-play SR for arbitrary blur kernels (DPSR).
- Deep unfolding: unroll a fixed number of optimization iterations into a trainable network (USRNet).
- Connect these to the MAP framework of Chapter 8.

## Primary reading

- **Zhang et al.** (CVPR 2019) — [*Deep Plug-and-Play Super-Resolution for Arbitrary Blur Kernels*](https://arxiv.org/abs/1903.12529)
- **Zhang et al.** (TPAMI 2022) — [*Plug-and-Play Image Restoration with Deep Denoiser Prior*](https://arxiv.org/abs/2008.13751)
- **Zhang et al.** (CVPR 2020) — [*Deep Unfolding Network for Image Super-Resolution*](https://arxiv.org/abs/2003.10428)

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
