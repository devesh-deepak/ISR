---
description: "What does this term mean?"
status: draft
---

# Glossary

**Guiding question.** What does this term mean?
{ .guiding-question }

Short definitions to keep you moving. Each term is developed properly in the chapter named in brackets.
Dotted abbreviations anywhere on the site show a definition when you hover over them.

Aliasing
:   High frequencies that masquerade as low ones after sampling below the Nyquist rate, seen as moiré and jagged edges. (Ch. 2)

Antialiasing filter
:   A low-pass filter applied before downsampling to remove frequencies the new grid cannot represent. (Ch. 2)

Arbitrary-scale SR
:   Super-resolution to any, possibly non-integer, scale factor with a single model. (Ch. 44)

Back-projection
:   Correcting an estimate by degrading it, comparing with the observation, and pushing the residual back. (Ch. 8)

Bicubic interpolation
:   Interpolation with a piecewise-cubic kernel over a 4 × 4 neighborhood; the standard SR baseline. (Ch. 5)

Blind SR
:   SR when the blur kernel, noise, or other degradation parameters are unknown. (Ch. 27)

Burst SR
:   SR from several rapidly captured frames of the same scene, usually handheld. (Ch. 52)

Charbonnier loss
:   A smooth approximation of the L1 loss, $\sqrt{e^2 + \varepsilon^2}$, robust to outliers. (Ch. 14)

Data consistency
:   The requirement that an HR estimate, when degraded by the forward model, reproduces the observed LR image. (Ch. 4)

Degradation model
:   The forward process that turns an HR image into the observed LR image: blur, downsampling, noise, compression. (Ch. 3)

Diffusion model
:   A generative model that learns to reverse a gradual noising process, generating images by iterative denoising. (Ch. 37)

Effective receptive field
:   The region of input pixels that actually influences an output pixel, usually much smaller than the theoretical receptive field. (Ch. 13)

Feature (perceptual) loss
:   A loss computed between deep-network features of two images rather than between their pixels. (Ch. 26)

Generative adversarial network (GAN)
:   A generator trained against a discriminator that tries to tell generated images from real ones. (Ch. 26)

Hallucination
:   Plausible detail produced by a prior that is not supported by the observed input. (Ch. 9, 43)

HR / LR
:   High resolution (the target or estimate) and low resolution (the observation). (Ch. 0)

Ill-posed problem
:   A problem whose solution does not exist, is not unique, or does not depend stably on the data. SR is ill-posed. (Ch. 4)

Implicit neural representation
:   A network that maps continuous coordinates to pixel values, so an image can be queried at any resolution. (Ch. 44)

Internal learning
:   Learning from the test image itself, for example from its downscaled copies. (Ch. 27)

MAP estimate
:   The most probable HR image under the posterior; equivalent to regularized least squares for Gaussian noise. (Ch. 4, 8)

MMSE estimate
:   The posterior mean, which minimizes expected squared error and tends to look blurry. (Ch. 4, 25)

Non-blind SR
:   SR with a known degradation model. (Ch. 4)

Null space
:   The set of image components that the degradation operator maps to zero, so the LR image carries no information about them. (Ch. 4)

Nyquist rate
:   Twice the highest frequency in a signal, the minimum sampling rate that avoids aliasing. (Ch. 2)

Perception–distortion trade-off
:   No estimator can be both optimally accurate (low distortion) and perfectly natural-looking (perception). (Ch. 25)

PixelShuffle (subpixel convolution)
:   A layer that rearranges $C r^2$ low-resolution channels into $C$ channels on an $r$-times larger grid. (Ch. 15)

Point spread function (PSF)
:   The image of a single point of light through the optical system; the blur kernel. (Ch. 2)

Prior
:   A model of which HR images are likely before seeing the observation: handcrafted, learned, or generative. (Ch. 4)

PSNR
:   Peak signal-to-noise ratio, $10 \log_{10}(\text{peak}^2 / \text{MSE})$ in decibels; higher is better. (Ch. 6)

Real-world SR
:   SR of real photographs whose degradations are unknown, mixed, and often nonlinear. (Ch. 28)

Receptive field
:   The input region that can influence one output value of a network. (Ch. 13)

Reference-based SR (RefSR)
:   SR that borrows detail from an additional high-resolution reference image. (Ch. 45)

Registration
:   Estimating the geometric alignment between images or frames, often to subpixel accuracy. (Ch. 7)

Residual learning
:   Predicting only the difference between the output and a simple estimate (such as the bicubic image). (Ch. 17)

Scale factor
:   The ratio between HR and LR size in each dimension, written ×2, ×4, and so on. (Ch. 0)

Self-ensemble
:   Averaging predictions over the eight flips and rotations of the input at test time, marked '+' in results tables. (Ch. 14)

Self-similarity
:   The tendency of small patches to recur within and across scales of the same image. (Ch. 10)

SSIM
:   Structural similarity index, comparing local luminance, contrast, and structure; 1 means identical. (Ch. 6)

Y channel
:   The luma channel of YCbCr. SR benchmarks traditionally compute PSNR and SSIM on Y only. (Ch. 1, 24)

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
