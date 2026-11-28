---
description: "Can we harvest blur kernels and noise from real photos instead of inventing them?"
status: planned
---

# Learning degradations from real images: kernel estimation and noise injection

**Guiding question.** Can we harvest blur kernels and noise from real photos instead of inventing them?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [28. Modeling real degradations](index.md) · [27.3 Kernel estimation](../27-blind-sr/03-kernel-estimation.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Estimate kernels from real images and collect noise patches from flat regions.
- Inject them when building training pairs; the NTIRE 2020 real-world SR challenge win.

## Primary reading

- **Ji et al.** (CVPRW 2020) — [*Real-world super-resolution via kernel estimation and noise injection*](https://openaccess.thecvf.com/content_CVPRW_2020/html/w31/Ji_Real-World_Super-Resolution_via_Kernel_Estimation_and_Noise_Injection_CVPRW_2020_paper.html)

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
