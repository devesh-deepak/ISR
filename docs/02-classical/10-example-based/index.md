---
description: "If one image doesn't contain enough information, can other images lend us their details?"
status: planned
---

# Example-based single-image super-resolution

**Guiding question.** If one image doesn't contain enough information, can other images lend us their details?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [9. Priors & the limits of reconstruction](../09-priors-and-limits.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.
    - **Era:** 2000–2015

## Pages in this chapter

<!-- progress:here -->

## Learning goals

- Define an image patch and an LR–HR patch pair. Explain patch matching, transferring candidate HR detail, overlapping patches, and combining their estimates.
- Compare external examples from a training set with internal recurrence of patterns across positions and scales in the input image.
- Class-specific priors: face hallucination as the first example-based SR (revisited in Chapter 46).

## Lab

- Show when patch recurrence can help with repeated textures and when unfamiliar structures create poor matches.

## Primary reading

- **Baker & Kanade** (IEEE FG 2000) — [*Hallucinating faces*](https://doi.org/10.1109/AFGR.2000.840616)

<!--
WRITING SCAFFOLD (invisible on the website)
Chapter overview pages tell the story that connects the pages listed above.
Change `status: planned` to `status: draft` when you start, and to `status: done` when finished.

## The story of this chapter

## How the methods compare
| Method | Year | Key idea | Cost | Main weakness |
|---|---|---|---|---|

## Quick check
1.
2.
-->
