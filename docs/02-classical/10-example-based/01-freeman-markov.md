---
description: "Can a dictionary of LR–HR patch pairs fill in missing high frequencies?"
status: planned
---

# Example-based SR with a Markov network

**Guiding question.** Can a dictionary of LR–HR patch pairs fill in missing high frequencies?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [10. Example-based SR](index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

## Learning goals

- Training data: band-pass LR patches paired with high-frequency HR patches, with contrast normalization.
- The Markov network: each patch must match its input and agree with its neighbors. The fast one-pass algorithm.
- Why it hallucinates plausible but sometimes wrong texture.

## Primary reading

- **Freeman, Jones & Pasztor** (IEEE Computer Graphics and Applications 2002) — [*Example-based super-resolution*](https://doi.org/10.1109/38.988747)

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
