---
description: "What do I need installed, and which images will every chapter reuse?"
status: planned
---

# Toolkit and the three running examples

**Guiding question.** What do I need installed, and which images will every chapter reuse?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [0.1 What is super-resolution?](01-problem-statement.md)

## Learning goals

- **Three recurring inputs.** One clean ×4 synthetic pair, one LR image with blur, noise, and JPEG compression, and one set of slightly shifted LR frames. Reuse the same crops across chapters so results stay comparable.
- **Environment.** Python, NumPy, Pillow or OpenCV, scikit-image, matplotlib, and PyTorch. Later: BasicSR or KAIR for training, pyiqa for metrics, and diffusers for diffusion models.
- **Reading images correctly.** `uint8` versus float, `[0, 1]` versus `[0, 255]`, RGB versus BGR (OpenCV), HWC versus CHW, 16-bit PNGs, EXIF orientation, and color profiles.
- **The resize trap.** MATLAB `imresize`, Pillow, OpenCV, and PyTorch implement 'bicubic' differently (kernel parameter, antialiasing, pixel alignment). They produce different LR images and different scores. Pick one, record it, and never mix them.
- **Reproducibility habits.** Fixed seeds, pinned package versions, one results folder per experiment, and a short README for every figure.

## Lab

- Create the three running examples once, save them with a README describing exactly how they were generated, and reuse them throughout the notes.
- Downscale the same image with four libraries and measure how different the LR outputs are.

## Primary reading

- **XPixel Group** (GitHub) — [*BasicSR: open-source image and video restoration toolbox*](https://github.com/XPixelGroup/BasicSR)
- **Chen et al.** (GitHub) — [*pyiqa: PyTorch toolbox for image quality assessment*](https://github.com/chaofengc/IQA-PyTorch)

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
