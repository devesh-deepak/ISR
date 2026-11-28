---
description: "What information does a low-resolution image retain?"
---

# Part I · Image formation and the inverse problem

**Main question.** What information does a low-resolution image retain?
{ .guiding-question }

Before any algorithm, we need a precise picture of what a camera does to a scene and what is lost along the way. This part builds that picture (pixels, frequencies, blur, sampling, and noise) and turns it into the forward model that every later method inverts. It ends by showing why the inversion has no unique answer, which is the most important idea in these notes.

## In this part

<!-- progress:here -->
