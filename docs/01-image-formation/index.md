---
description: "What does a low-resolution image keep from the scene, and what does it lose?"
---

# Part I · Image formation and the inverse problem

*What does a low-resolution image keep from the scene, and what does it lose?*
{ .bb-lead }

[Lesson 1](../00-start-here/01-problem-statement.md) showed that downsampling removes fine detail and that different
high-resolution (HR) images can produce the same low-resolution (LR) image. This part explains why. It follows an image
from the scene to the stored pixels, through sampling, blur, noise, and compression, and writes those steps as a
*degradation model* that maps an HR image $x$ to an LR image $y$. The last chapter treats estimating $x$ from $y$ as an
*inverse problem*, shows why it has no unique answer, and compares the main types of super-resolution.

## In this part

<!-- progress:here -->
