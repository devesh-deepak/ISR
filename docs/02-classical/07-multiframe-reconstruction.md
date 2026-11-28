---
description: "Can several slightly shifted low-resolution photos contain more detail than any one of them?"
status: planned
---

# The first super-resolution: multi-frame reconstruction

**Guiding question.** Can several slightly shifted low-resolution photos contain more detail than any one of them?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [3. The forward degradation model](../01-image-formation/03-degradation-model.md) · [4. The inverse problem & taxonomy](../01-image-formation/04-inverse-problem.md)
    - **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.
    - **Era:** 1984–1990s

## Learning goals

- Start with the often-cited 1984 work of Tsai and Huang on multi-frame reconstruction using the Fourier domain.
- Subpixel shifts and complementary samples. Identical frames help average independent noise, while suitably shifted observations may add spatial information.
- Follow registration → mapping to a common grid → fusion → reconstruction. Aliasing relationships, registration accuracy, and the assumptions behind frequency-domain reconstruction (global translation, shift-invariant blur).
- Image registration basics: phase correlation and Lucas–Kanade with subpixel accuracy.
- Noise and blur in the frequency domain (Kim, Bose & Valenzuela 1990), and why spatial-domain methods took over.

## Lab

- Generate complementary samples from a small HR grid, recover the grid from several shifted frames, then repeat with an alignment error.

## Primary reading

- **Tsai & Huang** (Advances in Computer Vision and Image Processing 1984) — [*Multiframe image restoration and registration (bibliographic record)*](https://cir.nii.ac.jp/crid/1570291226289224960?lang=en)
- **Park, Park & Kang** (IEEE Signal Processing Magazine 2003) — [*Super-Resolution Image Reconstruction: A Technical Overview*](https://ieeexplore.ieee.org/document/1203207)
- **Kim, Bose & Valenzuela** (IEEE TASSP 1990) — [*Recursive reconstruction of high resolution image from noisy undersampled multiframes*](https://doi.org/10.1109/29.56062)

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
