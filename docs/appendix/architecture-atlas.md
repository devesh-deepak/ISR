---
description: "How do the methods compare at a glance?"
status: planned
---

# Architecture atlas

**Guiding question.** How do the methods compare at a glance?
{ .guiding-question }

Add a row each time you finish a method page. Keep entries short and link to the notes for detail.
The first row shows the format.

| Method | Year | Family | Key idea | Training data and loss | Scales | Params | Paper | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SRCNN | 2014 | CNN | Three convolutions learn the patch pipeline end to end | T91 · MSE | ×2, ×3, ×4 (one model each) | ≈ 8 K | [ECCV 2014](https://mlanthology.org/eccv/2014/dong2014eccv-learning/) | [16](../04-cnn-architectures/16-srcnn.md) |

## Still to write

- For each method, record its key idea, task, training regime, scale support, main cost, and paper link.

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
