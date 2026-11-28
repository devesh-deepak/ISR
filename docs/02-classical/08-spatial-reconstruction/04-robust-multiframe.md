---
description: "What happens when some frames are misaligned or contain outliers?"
status: planned
---

# Robust multi-frame super-resolution

**Guiding question.** What happens when some frames are misaligned or contain outliers?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [8.3 MAP estimation & regularization](03-map-regularization.md)
    - **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.

## Learning goals

- L1 data terms and the median: robustness to registration errors and moving objects.
- Shift-and-add as a fast fusion step, followed by deblurring.
- Bilateral total variation as an edge-preserving prior.

## Lab

- Corrupt one of the shifted frames with a wrong shift; compare L2 and L1 reconstructions.

## Primary reading

- **Farsiu, Robinson, Elad & Milanfar** (IEEE TIP 2004) — [*Fast and robust multiframe super resolution*](https://pubmed.ncbi.nlm.nih.gov/15462143/)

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
