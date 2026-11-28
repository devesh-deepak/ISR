---
description: "Can we fuse frames without estimating motion precisely?"
status: planned
---

# Reconstruction without explicit motion: kernel regression and nonlocal means

**Guiding question.** Can we fuse frames without estimating motion precisely?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [8.4 Robust multi-frame SR](04-robust-multiframe.md)
    - **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.

## Learning goals

- Kernel regression for image reconstruction, and steering kernels that follow local edges.
- Generalizing nonlocal means to super-resolution: fuse similar patches across frames instead of registering whole frames.
- These patch-similarity ideas return later in self-similarity SR, non-local attention, and burst SR.

## Primary reading

- **Takeda, Farsiu & Milanfar** (IEEE TIP 2007) — [*Kernel regression for image processing and reconstruction*](https://doi.org/10.1109/TIP.2006.888330)
- **Protter, Elad, Takeda & Milanfar** (IEEE TIP 2009) — [*Generalizing the nonlocal-means to super-resolution reconstruction*](https://doi.org/10.1109/TIP.2008.2008067)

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
