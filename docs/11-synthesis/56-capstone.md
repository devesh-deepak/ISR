---
description: "Can you compare four eras of SR honestly, on the same images, with one protocol?"
status: planned
---

# A reproducible capstone

**Guiding question.** Can you compare four eras of SR honestly, on the same images, with one protocol?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [24. A reproducible protocol](../05-evaluation/24-protocol.md) · [28. Modeling real degradations](../06-perceptual-real-world/28-real-degradations/index.md) · [32. IPT & SwinIR](../07-transformers/32-ipt-swinir/index.md)

## Learning goals

- Compare bicubic, a trained SRCNN or EDSR-style CNN, a pretrained transformer such as SwinIR, and a blind real-world model such as Real-ESRGAN. Add one pretrained diffusion model for the advanced version.
- Use two evaluation tracks. For controlled synthetic ×4 images, report paired fidelity with one common protocol and compare models whose training assumptions match the track. For real degraded images, inspect crops, collect suitable perceptual or human assessments, and use paired scores only where aligned references exist.
- Produce a results table, linked-zoom comparisons, a runtime and memory table, and three explained failure cases. Publish configuration, dataset provenance, seeds, checkpoints, and execution steps.
- Write the final discussion around three questions. Where did each method improve reconstruction? Which details had independent evidence? What did each improvement cost in time and memory?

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
