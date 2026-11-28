---
description: "Which symbols mean what, everywhere in these notes?"
status: draft
---

# Notation

**Guiding question.** Which symbols mean what, everywhere in these notes?
{ .guiding-question }

Use these symbols on every page. When a paper uses different notation, translate it into this one.

## Images and operators

| Symbol | Meaning |
| --- | --- |
| $x$ | Unknown high-resolution (HR) image |
| $y$ | Observed low-resolution (LR) image |
| $\hat{x}$ | Estimate of $x$ produced by a method |
| $s$ | Scale factor (×2, ×4, …) |
| $k$ | Blur kernel or point spread function |
| $n$, $\sigma$ | Noise and its standard deviation |
| $\downarrow_s$, $\uparrow_s$ | Downsampling and upsampling by $s$ |
| $A$ | Degradation operator, so that $y = Ax + n$ |
| $A^\top$, $A^\dagger$ | Adjoint and pseudo-inverse of $A$ |
| $D_i$, $B_i$, $W_i$ | Decimation, blur, and warp for frame $i$ |
| $R(x)$, $\lambda$ | Regularizer (prior) and its weight |

## Probability

| Symbol | Meaning |
| --- | --- |
| $p(x)$ | Prior over HR images |
| $p(y \mid x)$ | Likelihood of the observation |
| $p(x \mid y)$ | Posterior |
| $\hat{x}_{\mathrm{MAP}}$, $\hat{x}_{\mathrm{MMSE}}$ | Posterior mode and posterior mean |

## Networks

| Symbol | Meaning |
| --- | --- |
| $f_\theta$ | Network with parameters $\theta$ |
| $\mathcal{L}$ | Training loss |
| $B \times C \times H \times W$ | Tensor shape: batch, channels, height, width |
| $r$ | PixelShuffle (subpixel) factor |
| $Q$, $K$, $V$, $d$ | Queries, keys, values, and head dimension |

## Diffusion

| Symbol | Meaning |
| --- | --- |
| $t$, $T$ | Diffusion step and total number of steps |
| $\beta_t$, $\alpha_t$, $\bar{\alpha}_t$ | Noise schedule |
| $\epsilon$, $\epsilon_\theta$ | Gaussian noise and the network that predicts it |
| $z$ | Latent code in latent diffusion |

## Conventions

- Images are floating-point values in $[0, 1]$ unless stated, so PSNR uses a peak value of 1.
- Unless stated, PSNR and SSIM are computed on the Y channel (BT.601) after removing $s$ pixels from each border.
- "×4" means that each spatial dimension grows four times, so the pixel count grows sixteen times.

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
