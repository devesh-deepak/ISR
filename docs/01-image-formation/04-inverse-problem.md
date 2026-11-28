---
description: "If many HR images explain the same LR image, what does it mean to 'solve' super-resolution?"
status: planned
---

# The inverse problem and the task taxonomy

**Guiding question.** If many HR images explain the same LR image, what does it mean to 'solve' super-resolution?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [3. The forward degradation model](03-degradation-model.md)

## Learning goals

- Ill-posedness (existence, uniqueness, stability), underdetermination, and identifiability.
- The null space of the degradation operator. Every HR estimate is a part fixed by the LR image plus a part the LR image cannot see; super-resolution is about filling in the second part.
- Reconstruction error, data consistency, and an image prior. Treat the degradation operator and the prior as separate modeling choices.
- The Bayesian view: posterior ∝ likelihood × prior. There are three ways to answer: the posterior mean (MMSE, safe but blurry), the posterior mode (MAP), and a posterior sample (sharp but possibly invented). This explains why PSNR-trained CNNs, GANs, and diffusion models behave so differently.
- Single-image SR (SISR), multi-image or burst SR, and video SR. Reference-based SR (RefSR) is a separate setting with an extra exemplar.
- Known-degradation (non-blind) SR, blind SR, and real-world SR. Fixed integer scale versus arbitrary scale. Paired versus unpaired training data.
- Set expectations for ambiguity. Downsampling agreement is a useful check, and distinct HR candidates can still satisfy it.

## Lab

- Take one LR image and construct three different HR images that all downsample back to it exactly by adding null-space components. Verify numerically, then compare them visually.

## Primary reading

- **Bertero & Boccacci** (1998) — *Introduction to Inverse Problems in Imaging, chapter 1*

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
