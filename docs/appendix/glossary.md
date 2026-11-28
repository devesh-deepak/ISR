---
description: "What does this term mean?"
status: done
---

# Glossary

Short definitions to keep you moving. The lesson or chapter in brackets explains each term properly.

Aliasing
:   High frequencies that masquerade as low ones after sampling too coarsely, seen as moiré and jagged edges. (Ch. 2)

Antialiasing filter
:   A low-pass filter applied before shrinking an image, removing detail the smaller grid cannot represent. (Lesson 2, Ch. 2)

Arbitrary-scale SR
:   Super-resolution to any scale factor, including non-integer ones, with a single model. (Ch. 44)

Back-projection
:   Correcting an estimate by shrinking it, comparing it with the observation, and pushing the difference back. (Ch. 8)

Bicubic interpolation
:   Enlarging an image by blending the 4 × 4 nearest pixels with a smooth curve; the standard baseline. (Lesson 2, Ch. 5)

Blind SR
:   Super-resolution when the blur, noise, or other degradation is unknown. (Ch. 27)

Burst SR
:   Super-resolution from several rapidly captured frames of the same scene. (Ch. 52)

Data consistency
:   The requirement that an enlarged estimate, shrunk again, reproduces the observed small image. (Lesson 1, Ch. 4)

Degradation model
:   The process that turns a high-resolution image into the observed one: blur, downsampling, noise, compression. (Ch. 3)

Diffusion model
:   A generative model that creates images by removing noise step by step. (Ch. 37)

Generative adversarial network (GAN)
:   A generator trained against a discriminator that tries to tell its outputs from real images. (Ch. 26)

Hallucination
:   Plausible detail produced by a model that is not supported by the input. (Lesson 1, Ch. 43)

HR / LR
:   High resolution (the original or the estimate) and low resolution (the small observed image). (Lesson 1)

Ill-posed problem
:   A problem without a unique, stable answer. Super-resolution is ill-posed because many originals shrink to the same image. (Lesson 1, Ch. 4)

Interpolation
:   Estimating new pixel values from nearby known ones, for example with nearest-neighbor, bilinear, or bicubic weights. (Lesson 2, Ch. 5)

MAP estimate
:   The most probable original under a probabilistic model; equivalent to regularized least squares for Gaussian noise. (Ch. 4, 8)

MMSE estimate
:   The average of all plausible originals. It minimizes squared error and tends to look blurry. (Ch. 4, 25)

MSE
:   Mean squared error: the average squared difference between two images, pixel by pixel. (Lesson 3)

Nearest-neighbor interpolation
:   Enlarging an image by copying the closest pixel, which produces blocky edges. (Lesson 2, Ch. 5)

Null space
:   The image components that the degradation removes completely, so the small image carries no information about them. (Ch. 4)

Perception–distortion trade-off
:   No method can be both as accurate as possible and perfectly natural-looking. (Ch. 25)

PixelShuffle (subpixel convolution)
:   A layer that rearranges $C r^2$ low-resolution channels into $C$ channels on an $r$ times larger grid. (Ch. 16)

Point spread function (PSF)
:   The image of a single point of light through a camera; the blur kernel. (Ch. 2)

Prior
:   A model of which images are likely before looking at the input: handcrafted, learned, or generative. (Ch. 4)

PSNR
:   Peak signal-to-noise ratio, $10 \log_{10}(\text{peak}^2 / \text{MSE})$, in decibels. Higher means closer pixels. (Lesson 3, Ch. 6)

Real-world SR
:   Super-resolution of real photographs, whose degradations are unknown, mixed, and often nonlinear. (Ch. 28)

Receptive field
:   The input region that can influence one output value of a network. (Ch. 13)

Reference-based SR (RefSR)
:   Super-resolution that borrows detail from an additional high-resolution reference image. (Ch. 45)

Registration
:   Estimating the alignment between images or frames, often to a fraction of a pixel. (Ch. 7)

Residual learning
:   Predicting only the difference between the output and a simple estimate such as the bicubic image. (Ch. 17)

Scale factor
:   The ratio between output and input size in each dimension, written ×2, ×4, and so on. (Lesson 1)

Self-ensemble
:   Averaging predictions over the eight flips and rotations of the input at test time, marked '+' in results tables. (Ch. 14)

Self-similarity
:   The tendency of small patches to recur within and across scales of the same image. (Ch. 10)

SSIM
:   Structural similarity index, comparing local brightness, contrast, and structure; 1 means identical. (Ch. 6)

Y channel
:   The brightness (luma) channel of YCbCr. SR benchmarks traditionally score only this channel. (Ch. 1, 24)
