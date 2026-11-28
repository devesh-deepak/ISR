---
description: "What does this term mean?"
status: done
---

# Glossary

Short definitions to keep you moving. The lesson or chapter in brackets explains each term properly.

Aliasing
:   High frequencies that masquerade as low ones after sampling too coarsely, seen as moiré and jagged edges. ([Ch. 2](../01-image-formation/02-sampling-aliasing-blur.md))

Antialiasing filter
:   A low-pass filter applied before shrinking an image, removing detail the smaller grid cannot represent. ([Lesson 2](../00-start-here/02-first-upscale.md#common-pitfalls), [Ch. 2](../01-image-formation/02-sampling-aliasing-blur.md))

Arbitrary-scale SR
:   Super-resolution to any scale factor, including non-integer ones, with a single model. ([Ch. 44](../09-specialized/44-arbitrary-scale/index.md))

Back-projection
:   Correcting an estimate by shrinking it, comparing it with the observation, and pushing the difference back. ([Ch. 8](../02-classical/08-spatial-reconstruction/index.md))

Bicubic interpolation
:   Enlarging an image by blending the 4 × 4 nearest pixels with a smooth curve; the standard baseline. ([Lesson 2](../00-start-here/02-first-upscale.md#how-bicubic-picks-each-new-pixel), [Ch. 5](../02-classical/05-interpolation/index.md))

Blind SR
:   Super-resolution when the blur, noise, or other degradation is unknown. ([Ch. 27](../06-perceptual-real-world/27-blind-sr/index.md))

Burst SR
:   Super-resolution from several rapidly captured frames of the same scene. ([Ch. 52](../10-video-deployment/52-burst/index.md))

Data consistency
:   The requirement that an enlarged estimate, shrunk again, reproduces the observed small image. ([Lesson 1](../00-start-here/01-problem-statement.md#one-gray-pixel-two-different-originals), [Ch. 4](../01-image-formation/04-inverse-problem.md))

Degradation model
:   The process that turns a high-resolution image into the observed one: blur, downsampling, noise, compression. ([Ch. 3](../01-image-formation/03-degradation-model.md))

Diffusion model
:   A generative model that creates images by removing noise step by step. ([Ch. 37](../08-generative/37-diffusion-basics.md))

Generative adversarial network (GAN)
:   A generator trained against a discriminator that tries to tell its outputs from real images. ([Ch. 26](../06-perceptual-real-world/26-perceptual-gans/index.md))

Hallucination
:   Plausible detail produced by a model that is not supported by the input. ([Lesson 1](../00-start-here/01-problem-statement.md#where-can-new-detail-come-from), [Ch. 43](../08-generative/43-hallucination-uncertainty.md))

HR / LR
:   High resolution (the original or the estimate) and low resolution (the small observed image). ([Lesson 1](../00-start-here/01-problem-statement.md#see-what-was-lost))

Ill-posed problem
:   A problem without a unique, stable answer. Super-resolution is ill-posed because many originals shrink to the same image. ([Lesson 1](../00-start-here/01-problem-statement.md#one-gray-pixel-two-different-originals), [Ch. 4](../01-image-formation/04-inverse-problem.md))

Interpolation
:   Estimating new pixel values from nearby known ones, for example with nearest-neighbor, bilinear, or bicubic weights. ([Lesson 2](../00-start-here/02-first-upscale.md#how-bicubic-picks-each-new-pixel), [Ch. 5](../02-classical/05-interpolation/index.md))

MAP estimate
:   The most probable original under a probabilistic model; equivalent to regularized least squares for Gaussian noise. ([Ch. 4](../01-image-formation/04-inverse-problem.md), [Ch. 8](../02-classical/08-spatial-reconstruction/index.md))

MMSE estimate
:   The average of all plausible originals. It minimizes squared error and tends to look blurry. ([Ch. 4](../01-image-formation/04-inverse-problem.md), [Ch. 25](../06-perceptual-real-world/25-perception-distortion.md))

MSE
:   Mean squared error: the average squared difference between two images, pixel by pixel. ([Lesson 3](../00-start-here/03-measure-psnr.md#psnr-in-two-steps))

Nearest-neighbor interpolation
:   Enlarging an image by copying the closest pixel, which produces blocky edges. ([Lesson 2](../00-start-here/02-first-upscale.md#compare-the-whiskers), [Ch. 5](../02-classical/05-interpolation/index.md))

Null space
:   The image components that the degradation removes completely, so the small image carries no information about them. ([Ch. 4](../01-image-formation/04-inverse-problem.md))

Perception–distortion trade-off
:   No method can be both as accurate as possible and perfectly natural-looking. ([Ch. 25](../06-perceptual-real-world/25-perception-distortion.md))

PixelShuffle (subpixel convolution)
:   A layer that rearranges $C r^2$ low-resolution channels into $C$ channels on an $r$ times larger grid. ([Ch. 16](../04-cnn-architectures/16-upsampling-layers.md))

Point spread function (PSF)
:   The image of a single point of light through a camera; the blur kernel. ([Ch. 2](../01-image-formation/02-sampling-aliasing-blur.md))

Prior
:   A model of which images are likely before looking at the input: handcrafted, learned, or generative. ([Ch. 4](../01-image-formation/04-inverse-problem.md))

PSNR
:   Peak signal-to-noise ratio, $10 \log_{10}(\text{peak}^2 / \text{MSE})$, in decibels. Higher means closer pixels. ([Lesson 3](../00-start-here/03-measure-psnr.md#psnr-in-two-steps), [Ch. 6](../02-classical/06-first-metrics.md))

Real-world SR
:   Super-resolution of real photographs, whose degradations are unknown, mixed, and often nonlinear. ([Ch. 28](../06-perceptual-real-world/28-real-degradations/index.md))

Receptive field
:   The input region that can influence one output value of a network. ([Ch. 13](../03-dl-foundations/13-cnn-concepts.md))

Reference-based SR (RefSR)
:   Super-resolution that borrows detail from an additional high-resolution reference image. ([Ch. 45](../09-specialized/45-reference-based.md))

Registration
:   Estimating the alignment between images or frames, often to a fraction of a pixel. ([Ch. 7](../02-classical/07-multiframe-reconstruction.md))

Residual learning
:   Predicting only the difference between the output and a simple estimate such as the bicubic image. ([Ch. 17](../04-cnn-architectures/17-deeper-faster/index.md))

Scale factor
:   The ratio between output and input size in each dimension, written ×2, ×4, and so on. ([Lesson 1](../00-start-here/01-problem-statement.md#see-what-was-lost))

Self-ensemble
:   Averaging predictions over the eight flips and rotations of the input at test time, marked '+' in results tables. ([Ch. 14](../03-dl-foundations/14-training.md))

Self-similarity
:   The tendency of small patches to recur within and across scales of the same image. ([Ch. 10](../02-classical/10-example-based/index.md))

SSIM
:   Structural similarity index, comparing local brightness, contrast, and structure; 1 means identical. ([Ch. 6](../02-classical/06-first-metrics.md))

Y channel
:   The brightness (luma) channel of YCbCr. SR benchmarks traditionally score only this channel. ([Ch. 1](../01-image-formation/01-images-as-signals.md), [Ch. 24](../05-evaluation/24-protocol.md))
