---
description: "How do we sample plausible detail, and keep it faithful to the input?"
---

# Part VIII · Generative SR: flows and diffusion

**Main question.** How do we sample plausible detail, and keep it faithful to the input?
{ .guiding-question }

Instead of predicting one average answer, generative models sample from the many HR images that are consistent with the input. This part builds diffusion models from scratch, follows them from SR3 to training-free solvers, text-to-image priors, one-step models, and diffusion transformers, and ends with the hardest question in modern SR: how to tell evidence from invention.

## In this part

<!-- progress:here -->
