---
description: "How do games render at 1080p and display at 4K with high frame rates?"
status: planned
---

# Real-time upscaling in games and streaming

**Guiding question.** How do games render at 1080p and display at 4K with high frame rates?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [53. Video SR](53-video/index.md) · [21. Lightweight & mobile SR](../04-cnn-architectures/21-lightweight/index.md)
    - **Where the detail comes from:** Neighboring video frames, aligned over time.

## Learning goals

- Spatial upscalers: edge-adaptive upsampling plus sharpening (AMD FSR 1).
- Temporal upscalers with jittered rendering and motion vectors (NVIDIA DLSS 2 and later, AMD FSR 2 and later, Intel XeSS, Apple MetalFX).
- Neural supersampling for real-time rendering.
- Upscaling versus frame generation; super-resolution inside video codecs (AV1) and video players.
- What differs from photo SR: hard latency budgets, temporal stability, and extra render-time inputs.

## Primary reading

- **Xiao et al.** (ACM TOG 2020) — [*Neural supersampling for real-time rendering*](https://doi.org/10.1145/3386569.3392376)
- **AMD** (GPUOpen) — [*FidelityFX Super Resolution 1 (FSR 1)*](https://gpuopen.com/fidelityfx-superresolution/)
- **NVIDIA** (nvidia.com) — [*DLSS technology overview*](https://www.nvidia.com/en-us/geforce/technologies/dlss/)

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
