---
description: "How do we write down, precisely, what turned the HR scene into the LR image?"
status: planned
---

# The forward degradation model

**Guiding question.** How do we write down, precisely, what turned the HR scene into the LR image?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [2. Sampling, aliasing & blur](02-sampling-aliasing-blur.md)

## Learning goals

- Write a simplified single-image model as $y = (x \ast k)\downarrow_s + n$, with HR image $x$, kernel $k$, downsampling factor $s$, and noise $n$. Add compression as a separate operator when needed.
- Write the same model as one linear operator, $y = Ax + n$, and meet its adjoint $A^\top$ ('upsample, then blur'). Every reconstruction method later uses $A$ and $A^\top$.
- Extend it to multiple views as $y_i = D_i B_i W_i x + n_i$, with warp $W_i$, blur $B_i$, and sampling $D_i$. Explain what changes for RAW versus processed RGB.
- The standard benchmark degradations: BI (bicubic downsampling), BD (Gaussian blur, then downsampling), and DN (downsampling plus noise).
- Compare a known bicubic degradation, a known blur-plus-downsampling pipeline, and an unknown real camera or Internet pipeline.
- The camera pipeline (ISP): demosaicing, white balance, denoising, sharpening, tone mapping, and JPEG. These steps make real degradations nonlinear and spatially varying.

## Lab

- Build selectable blur, downsampling, noise, and JPEG stages and inspect how their ordering changes the LR image.

## Primary reading

- **Elad & Feuer** (IEEE TIP 1997) — [*Restoration of a single superresolution image from several blurred, noisy, and undersampled measured images*](https://doi.org/10.1109/83.650118)
- **Liu et al.** (TPAMI 2022) — [*Blind Image Super-Resolution: A Survey and Beyond*](https://arxiv.org/abs/2107.03055)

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
