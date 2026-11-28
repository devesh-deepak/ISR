---
description: "How far can reconstruction go on its own, and why did the field turn to learning?"
status: planned
---

# Image priors and the limits of reconstruction

**Guiding question.** How far can reconstruction go on its own, and why did the field turn to learning?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [8. Spatial-domain reconstruction](08-spatial-reconstruction/index.md)
    - **Where the detail comes from:** Assumptions about natural images (smoothness, sparse edges) written as a prior.

## Learning goals

- Compare smoothness, edge-preserving total variation (TV), and robust priors. Introduce the role of the regularization weight.
- Single-image edge priors: the gradient profile prior and imposed edge statistics.
- Baker and Kanade: as magnification grows, reconstruction constraints carry less and less information. 'Hallucination' from recognition-based priors.
- Lin and Shum: fundamental limits of reconstruction-based SR under local translation.
- The conclusion that motivates the rest of Part II: large magnifications need priors learned from data.

## Lab

- Run your MAP solver at ×2, ×4, and ×8 on the shifted-frames example and plot the error against scale.

## Primary reading

- **Baker & Kanade** (TPAMI 2002) — [*Limits on super-resolution and how to break them*](https://doi.org/10.1109/TPAMI.2002.1033210)
- **Lin & Shum** (TPAMI 2004) — [*Fundamental limits of reconstruction-based superresolution algorithms under local translation*](https://doi.org/10.1109/TPAMI.2004.1261081)
- **Sun, Xu & Shum** (CVPR 2008) — [*Image super-resolution using gradient profile prior*](https://doi.org/10.1109/CVPR.2008.4587659)
- **Fattal** (ACM TOG (SIGGRAPH) 2007) — [*Image upsampling via imposed edge statistics*](https://doi.org/10.1145/1276377.1276496)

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
