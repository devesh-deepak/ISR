---
description: "How does SR change when every pixel is a measurement of the Earth?"
status: planned
---

# Remote-sensing SR

**Guiding question.** How does SR change when every pixel is a measurement of the Earth?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [7. Multi-frame reconstruction](../02-classical/07-multiframe-reconstruction.md) · [24. A reproducible protocol](../05-evaluation/24-protocol.md)
    - **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.

## Learning goals

- Single-image and multi-temporal satellite SR (the PROBA-V challenge and HighRes-net), and the WorldStrat dataset.
- Pansharpening: fusing a high-resolution panchromatic band with lower-resolution multispectral bands.
- Hyperspectral SR and sensor-specific modulation transfer functions.
- Radiometric fidelity: for measurement, compare recovered values against a calibrated or otherwise independent reference.

## Primary reading

- **Deudon et al.** (arXiv 2020) — [*HighRes-net: Recursive Fusion for Multi-Frame Super-Resolution of Satellite Imagery*](https://arxiv.org/abs/2002.06460)
- **Cornebise et al.** (NeurIPS 2022 Datasets & Benchmarks) — [*Open High-Resolution Satellite Imagery: The WorldStrat Dataset -- With Application to Super-Resolution*](https://arxiv.org/abs/2207.06418)
- **Masi, Cozzolino, Verdoliva & Scarpa** (Remote Sensing 2016) — [*Pansharpening by convolutional neural networks*](https://doi.org/10.3390/rs8070594)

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
