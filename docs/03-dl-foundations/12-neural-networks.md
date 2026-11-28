---
description: "What is a neural network, and how does it learn from examples?"
status: planned
---

# Neural networks in one chapter

**Guiding question.** What is a neural network, and how does it learn from examples?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [6. Measuring quality: PSNR & SSIM](../02-classical/06-first-metrics.md)

## Learning goals

- Neurons, linear layers, nonlinearities, and multilayer perceptrons.
- Loss functions, gradient descent, and stochastic gradient descent.
- Backpropagation as the chain rule, and autograd in PyTorch.
- Overfitting and generalization; training, validation, and test sets.
- PyTorch tensors: shapes (B × C × H × W), dtypes, and devices.

## Lab

- Train a tiny MLP that maps a 3 × 3 LR patch to the HR pixels at its center, a learned interpolator, and compare it with bicubic.

## Primary reading

- **Goodfellow, Bengio & Courville** (MIT Press 2016) — [*Deep Learning, chapters 6–8*](https://www.deeplearningbook.org/)
- **Zhang, Lipton, Li & Smola** (online book) — [*Dive into Deep Learning*](https://d2l.ai/)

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
