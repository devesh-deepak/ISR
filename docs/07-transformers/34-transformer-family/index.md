---
description: "After SwinIR, what did transformer designs change, and what did each change buy?"
status: planned
---

# The SR transformer family tree

**Guiding question.** After SwinIR, what did transformer designs change, and what did each change buy?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [33. HAT & interpretability](../33-hat-lam/index.md)
    - **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.
    - **Era:** 2022–2024

## Pages in this chapter

<!-- progress:here -->

## Learning goals

- Design axes: window shape and size, mixing across windows, channel versus spatial attention, token dictionaries, and pretraining.
- Compare efficient variants through window size, token count, attention placement, tiling, memory, and runtime.

## Lab

- Compare EDSR, SwinIR, and HAT where pretrained models match the same degradation and scale. Inspect repeated structure, boundary artifacts, and end-to-end latency.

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
