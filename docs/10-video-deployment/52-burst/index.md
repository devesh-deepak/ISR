---
description: "How do modern phones turn a handheld burst into one sharper photo?"
status: planned
---

# Burst and multi-frame image SR

**Guiding question.** How do modern phones turn a handheld burst into one sharper photo?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [7. Multi-frame reconstruction](../../02-classical/07-multiframe-reconstruction.md) · [8. Spatial-domain reconstruction](../../02-classical/08-spatial-reconstruction/index.md)
    - **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.
    - **Era:** 2016–2023

## Pages in this chapter

<!-- progress:here -->

## Learning goals

- Return to the 1984 problem with modern learned alignment and feature fusion.
- Cover reference-frame selection, optical flow or deformable alignment, occlusion, confidence weighting, and sensor noise.
- Compare RGB bursts and RAW bursts. Introduce demosaicing, Bayer sampling, and the order of processing stages.

## Lab

- Compare the single best frame with registered fusion on the same synthetic sequence. Add motion and exposure changes, then inspect alignment failures and ghosting.

<!--
WRITING SCAFFOLD (invisible on the website)
Chapter overview pages tell the story that connects the pages listed above.
Change `status: planned` to `status: draft` when you start, and to `status: done` when finished.

## The story of this chapter

## How the methods compare
| Method | Year | Key idea | Cost | Main weakness |
|---|---|---|---|---|

## Quick check
1.
2.
-->
