---
description: "Given a small, blurry photograph, how can we produce a larger image whose details are as faithful as the available evidence allows?"
status: planned
---

# What is image super-resolution?

**Guiding question.** Given a small, blurry photograph, how can we produce a larger image whose details are as faithful as the available evidence allows?
{ .guiding-question }

## Learning goals

- **Input.** One or more low-resolution (LR) images. State the scale factor, the assumed degradation, and whether the inputs are aligned.
- **Output.** A high-resolution (HR) estimate on a specified pixel grid. For example, ×4 converts a 128 × 96 image into a 512 × 384 image: four times the width and height, sixteen times the pixel count.
- **Objective.** Estimate edges, structures, and textures while preserving the evidence in the input. Decide whether the application values fidelity, visual realism, downstream task performance, or a balance.
- **Core ambiguity.** Under 2 × 2 averaging, a flat patch with all values equal to 100 and a checkerboard alternating between 0 and 200 both become a single pixel of value 100. The same LR pixel is compatible with different HR scenes.
- **What SR is not.** Separate it from denoising, deblurring, and compression-artifact removal (related restoration tasks); from *optical* super-resolution microscopy (STED, PALM/STORM), which beats the diffraction limit physically; and from the 'zoom and enhance' of TV dramas, which invents evidence.
- **Where SR is used.** Smartphone zoom, game and video upscaling, satellite and aerial imagery, medical and microscopy imaging, photo and film restoration, OCR and detection pre-processing, and the upsampling stages of text-to-image generators.
- **The running question.** Where does the new detail come from? Nearby pixels, extra measurements, assumptions about natural images, training examples, recurring patterns, or a generative model. Every later chapter answers it differently.

## Lab

- **Opening visual.** Show the LR input, bicubic output, and known HR target with linked zoom. Include a flat area, a diagonal edge, and a fine repeating pattern.
- Build two different 4 × 4 patches that average-pool to the same 2 × 2 output, and verify it numerically.

## Primary reading

- **Moser et al.** (TPAMI 2023) — [*Hitchhiker's Guide to Super-Resolution: Introduction and Recent Advances*](https://arxiv.org/abs/2209.13131)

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
