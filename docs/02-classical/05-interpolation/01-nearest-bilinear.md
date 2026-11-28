---
description: "What is the simplest way to fill in missing pixels, and what does it cost?"
status: planned
---

# Nearest-neighbor and bilinear interpolation

**Guiding question.** What is the simplest way to fill in missing pixels, and what does it cost?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [5. Interpolation](index.md)
    - **Where the detail comes from:** Nearby pixels of the same image. Interpolation adds no new information.

## Learning goals

- A 1D between-sample example: nearest neighbor as a box kernel, linear interpolation as a tent kernel.
- Bilinear interpolation in 2D as two 1D passes (separability).
- Compare blockiness (nearest) with blur (bilinear) on 2D edge crops.

## Lab

- Compute one bilinear pixel by hand and check it against your library's output.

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
