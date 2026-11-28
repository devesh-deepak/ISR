---
description: "What does each metric actually reward, and when does it mislead?"
status: planned
---

# Measuring fidelity, perceptual quality, and cost

**Guiding question.** What does each metric actually reward, and when does it mislead?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [6. Measuring quality: PSNR & SSIM](../02-classical/06-first-metrics.md) · [22. Datasets & benchmarks](22-datasets.md)

## Learning goals

- **Paired fidelity.** MAE, MSE, PSNR, SSIM, and MS-SSIM, and the implementation differences between libraries.
- **Perceptual comparison.** LPIPS and DISTS for paired feature-space comparison. Distribution-level metrics such as FID and KID, and why an aggregate score has limited meaning on a tiny set.
- **Unpaired assessment.** Cautious use of no-reference metrics (NIQE, BRISQUE, Ma, PI, and learned scorers such as MUSIQ, MANIQA, CLIP-IQA, TOPIQ, and Q-Align) alongside user preference studies, source consistency checks, and inspected crops.
- **Efficiency.** Parameters, MACs or FLOPs with the counting convention, inference latency, peak memory, input and output sizes, hardware, and precision. Distinguish measured speed from theoretical work.

## Lab

- Score bicubic, a PSNR-oriented CNN, and a GAN-based model with pyiqa on the same crops. Find a case where the metrics disagree with your eyes.

## Primary reading

- **Zhang et al.** (CVPR 2018) — [*The Unreasonable Effectiveness of Deep Features as a Perceptual Metric*](https://arxiv.org/abs/1801.03924)
- **Ding et al.** (TPAMI 2022) — [*Image Quality Assessment: Unifying Structure and Texture Similarity*](https://arxiv.org/abs/2004.07728)
- **Mittal, Soundararajan & Bovik** (IEEE SPL 2013) — [*Making a 'completely blind' image quality analyzer (NIQE)*](https://doi.org/10.1109/LSP.2012.2227726)
- **Ma et al.** (CVIU 2017) — [*Learning a No-Reference Quality Metric for Single-Image Super-Resolution*](https://arxiv.org/abs/1612.05890)
- **Wu et al.** (ICML 2024) — [*Q-Align: Teaching LMMs for Visual Scoring via Discrete Text-Defined Levels*](https://arxiv.org/abs/2312.17090)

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
