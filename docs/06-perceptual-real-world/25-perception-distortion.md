---
description: "Why does minimizing pixel error produce smooth results, and what is the price of realism?"
status: planned
---

# From pixel fidelity to perceptual quality

**Guiding question.** Why does minimizing pixel error produce smooth results, and what is the price of realism?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [4. The inverse problem & taxonomy](../01-image-formation/04-inverse-problem.md) · [23. Quality metrics in depth](../05-evaluation/23-metrics.md)

## Learning goals

- Explain why averaging several plausible details looks smooth: the MMSE estimate from Chapter 4, seen in real outputs.
- The perception–distortion trade-off: no method can be both optimally accurate and perfectly natural-looking.
- The PIRM 2018 challenge: evaluating methods in perception–distortion regions with the Perceptual Index.

## Lab

- Average ten plausible HR textures that share one LR image. Measure the PSNR of the average and of each sample, then compare them visually.

## Primary reading

- **Blau & Michaeli** (CVPR 2018) — [*The perception-distortion tradeoff*](https://openaccess.thecvf.com/content_cvpr_2018/html/Blau_The_Perception-Distortion_Tradeoff_CVPR_2018_paper.html)
- **Blau et al.** (ECCVW 2018) — [*The 2018 PIRM Challenge on Perceptual Image Super-resolution*](https://arxiv.org/abs/1809.07517)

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
