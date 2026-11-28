---
description: "Does super-resolution actually help a downstream task, and if so, how should we train it?"
status: planned
---

# Task-driven SR

**Guiding question.** Does super-resolution actually help a downstream task, and if so, how should we train it?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [24. A reproducible protocol](../05-evaluation/24-protocol.md)

## Learning goals

- Connect SR to downstream OCR, detection, segmentation, or measurement.
- Is SR helpful for other vision tasks? Evidence from controlled studies.
- Task-driven losses that backpropagate a detector's loss into the SR network.
- When to skip pixels entirely and super-resolve features instead.

## Primary reading

- **Dai et al.** (WACV 2016) — [*Is Image Super-resolution Helpful for Other Vision Tasks?*](https://arxiv.org/abs/1509.07009)
- **Haris et al.** (arXiv 2018) — [*Task-Driven Super Resolution: Object Detection in Low-resolution Images*](https://arxiv.org/abs/1803.11316)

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
