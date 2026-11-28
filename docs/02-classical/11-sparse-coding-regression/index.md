---
description: "How can we learn a compact mapping from LR patches to HR patches, and make it fast?"
status: planned
---

# Sparse coding and fast regression

**Guiding question.** How can we learn a compact mapping from LR patches to HR patches, and make it fast?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [10. Example-based SR](../10-example-based/index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.
    - **Era:** 2008–2016

## Pages in this chapter

<!-- progress:here -->

## Learning goals

- The progression from coupled dictionaries to precomputed regressors to learned filters. Each step trades flexibility for speed.
- Compare four possible sources of information or assumptions before introducing deep learning: extra observations, handcrafted priors, external examples, and internal recurrence.
- Why SRCNN later described itself as a sparse-coding pipeline turned into a CNN.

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
