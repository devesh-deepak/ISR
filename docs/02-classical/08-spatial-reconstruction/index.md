---
description: "How do we turn 'the estimate must explain every observation' into an algorithm?"
status: planned
---

# Spatial-domain reconstruction

**Guiding question.** How do we turn 'the estimate must explain every observation' into an algorithm?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [4. The inverse problem & taxonomy](../../01-image-formation/04-inverse-problem.md) · [7. Multi-frame reconstruction](../07-multiframe-reconstruction.md)
    - **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.
    - **Era:** 1989–2009

## Pages in this chapter

<!-- progress:here -->

## Learning goals

- Derive the shared optimization view $\hat{x}=\arg\min_x \left[\lVert Ax-y\rVert^2+\lambda R(x)\right]$ and place every method in this chapter on it.
- Why spatial-domain methods replaced frequency-domain ones: general motion, spatially varying blur, and easy inclusion of priors.
- Compare the methods by data term, prior, and optimizer.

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
