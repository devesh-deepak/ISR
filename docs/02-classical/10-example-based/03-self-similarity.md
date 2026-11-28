---
description: "Can an image super-resolve itself using its own repeated patterns?"
status: planned
---

# Super-resolution from a single image: internal self-similarity

**Guiding question.** Can an image super-resolve itself using its own repeated patterns?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [10. Example-based SR](index.md)
    - **Where the detail comes from:** Internal recurrence: similar patches inside the input image itself.

## Learning goals

- Patch recurrence within and across scales: classical and example-based constraints in one framework.
- Local self-examples for fast image and video upscaling.
- Transformed self-exemplars for urban scenes with perspective, the paper that introduced Urban100.

## Lab

- Search a downscaled copy of an image for matches to each patch; visualize where good matches exist.

## Primary reading

- **Glasner, Bagon & Irani** (ICCV 2009) — [*Super-resolution from a single image*](https://pages.cs.wisc.edu/~dyer/cs534/papers/super-resolution2009.pdf)
- **Freedman & Fattal** (ACM TOG 2011) — [*Image and video upscaling from local self-examples*](https://doi.org/10.1145/1944846.1944852)
- **Huang, Singh & Ahuja** (CVPR 2015) — [*Single image super-resolution from transformed self-exemplars*](https://openaccess.thecvf.com/content_cvpr_2015/html/Huang_Single_Image_Super-Resolution_2015_CVPR_paper.html)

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
