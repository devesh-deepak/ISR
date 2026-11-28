---
description: "The complete outline of the notes: every part, chapter, and page with its learning goals."
---

# Full syllabus

The complete outline of these notes: 12 parts (0 and I–XI), 60 chapters (0–59), and 151 pages. Every entry links to its page, so you can jump straight to any topic. Pages that are not yet written already show their learning goals and readings.

!!! tip "How to use this page"
    Read it once from top to bottom to see the whole arc, then use the [roadmap](roadmap.md) to choose a path and the [progress page](progress.md) to see what is written so far.

## Start here

*What should a super-resolution system do?*

### [0.1 What is super-resolution?](../00-start-here/01-problem-statement.md)

**Q:** Given a small, blurry photograph, how can we produce a larger image whose details are as faithful as the available evidence allows?

- **Input.** One or more low-resolution (LR) images. State the scale factor, the assumed degradation, and whether the inputs are aligned.
- **Output.** A high-resolution (HR) estimate on a specified pixel grid. For example, ×4 converts a 128 × 96 image into a 512 × 384 image: four times the width and height, sixteen times the pixel count.
- **Objective.** Estimate edges, structures, and textures while preserving the evidence in the input. Decide whether the application values fidelity, visual realism, downstream task performance, or a balance.
- **Core ambiguity.** Under 2 × 2 averaging, a flat patch with all values equal to 100 and a checkerboard alternating between 0 and 200 both become a single pixel of value 100. The same LR pixel is compatible with different HR scenes.
- **What SR is not.** Separate it from denoising, deblurring, and compression-artifact removal (related restoration tasks); from *optical* super-resolution microscopy (STED, PALM/STORM), which beats the diffraction limit physically; and from the 'zoom and enhance' of TV dramas, which invents evidence.
- **Where SR is used.** Smartphone zoom, game and video upscaling, satellite and aerial imagery, medical and microscopy imaging, photo and film restoration, OCR and detection pre-processing, and the upsampling stages of text-to-image generators.
- **The running question.** Where does the new detail come from? Nearby pixels, extra measurements, assumptions about natural images, training examples, recurring patterns, or a generative model. Every later chapter answers it differently.

**Lab.** **Opening visual.** Show the LR input, bicubic output, and known HR target with linked zoom. Include a flat area, a diagonal edge, and a fine repeating pattern. Build two different 4 × 4 patches that average-pool to the same 2 × 2 output, and verify it numerically.

**Read.** [Moser et al. (TPAMI 2023)](https://arxiv.org/abs/2209.13131)

### [0.2 A short history](../00-start-here/02-history.md)

**Q:** How did the field move from interpolation to diffusion models, and why in that order?

- For each era, name the dominant source of new detail and the method that made it practical.
- Explain why the teaching order of these notes differs from the historical order.
- Know the challenges that shaped the field: NTIRE (since 2017), PIRM 2018, AIM (2019–2022), and Mobile AI.

**Read.** [Nasrollahi & Moeslund (Machine Vision and Applications 2014)](https://doi.org/10.1007/s00138-014-0623-4) · [Yang, Ma & Yang (ECCV 2014)](https://doi.org/10.1007/978-3-319-10593-2_25)

### [0.3 Toolkit & running examples](../00-start-here/03-toolkit.md)

**Q:** What do I need installed, and which images will every chapter reuse?

- **Three recurring inputs.** One clean ×4 synthetic pair, one LR image with blur, noise, and JPEG compression, and one set of slightly shifted LR frames. Reuse the same crops across chapters so results stay comparable.
- **Environment.** Python, NumPy, Pillow or OpenCV, scikit-image, matplotlib, and PyTorch. Later: BasicSR or KAIR for training, pyiqa for metrics, and diffusers for diffusion models.
- **Reading images correctly.** `uint8` versus float, `[0, 1]` versus `[0, 255]`, RGB versus BGR (OpenCV), HWC versus CHW, 16-bit PNGs, EXIF orientation, and color profiles.
- **The resize trap.** MATLAB `imresize`, Pillow, OpenCV, and PyTorch implement 'bicubic' differently (kernel parameter, antialiasing, pixel alignment). They produce different LR images and different scores. Pick one, record it, and never mix them.
- **Reproducibility habits.** Fixed seeds, pinned package versions, one results folder per experiment, and a short README for every figure.

**Lab.** Create the three running examples once, save them with a README describing exactly how they were generated, and reuse them throughout the notes. Downscale the same image with four libraries and measure how different the LR outputs are.

**Read.** [XPixel Group (GitHub)](https://github.com/XPixelGroup/BasicSR) · [Chen et al. (GitHub)](https://github.com/chaofengc/IQA-PyTorch)

## [Part I · Image formation and the inverse problem](../01-image-formation/index.md)

*What information does a low-resolution image retain?*

### [1. Images as sampled signals](../01-image-formation/01-images-as-signals.md)

**Q:** What exactly is a digital image, and what does 'resolution' really mean?

- Pixels, channels, tensors, and image dimensions. Resolution versus sharpness, and spatial versus intensity resolution.
- Grayscale, RGB, luminance and chroma (YCbCr, the color space behind the 'Y-channel PSNR' that SR papers report), pixel ranges, and bit depth.
- Gamma-encoded (sRGB) values versus linear light, and why resizing in linear light can differ from resizing gamma-encoded values.
- Pixel coordinate conventions: pixel centers versus corners, the half-pixel offset, and PyTorch's `align_corners`. Why a ×2 upsample can silently shift an image by half a pixel.
- Read a pixel grid and trace the dimensions of an image from input through output.

**Lab.** Load an image and print its shape, dtype, and range. Convert RGB → YCbCr (BT.601) and back, and measure the round-trip error. Downscale a fine test pattern in sRGB and in linear light, and compare the results.

**Read.** Gonzalez & Woods (4th ed., 2018) · Poynton (2nd ed., 2012)

### [2. Sampling, aliasing & blur](../01-image-formation/02-sampling-aliasing-blur.md)

**Q:** Why do fine patterns turn into moiré, and what happens to a scene before it ever becomes pixels?

- Continuous scenes, spatial frequency, and the Fourier transform. Use a 1D example before the 2D frequency-domain explanation.
- The Nyquist idea and signal bandwidth. Why sampling below the Nyquist rate folds high frequencies into false low ones (aliasing).
- Show how stripes produce moiré under decimation and how antialiasing (low-pass) filtering changes that result.
- The point spread function (PSF), blur kernels, defocus, and motion blur. The optical and modulation transfer functions (OTF and MTF).
- Sensor sampling: pixel integration, fill factor, and the Bayer color filter array. Is a given camera limited by diffraction or by pixel pitch?

**Lab.** Decimate a zone plate with and without a low-pass filter. Plot both spectra and explain where the moiré comes from. Blur a point source with Gaussian, disk (defocus), and line (motion) kernels and compare their frequency responses.

**Read.** [Shannon (Proc. IRE 1949)](https://doi.org/10.1109/JRPROC.1949.232969) · [Smith (online book)](https://www.dspguide.com/ch3.htm)

### [3. The forward degradation model](../01-image-formation/03-degradation-model.md)

**Q:** How do we write down, precisely, what turned the HR scene into the LR image?

- Write a simplified single-image model as $y = (x \ast k)\downarrow_s + n$, with HR image $x$, kernel $k$, downsampling factor $s$, and noise $n$. Add compression as a separate operator when needed.
- Write the same model as one linear operator, $y = Ax + n$, and meet its adjoint $A^\top$ ('upsample, then blur'). Every reconstruction method later uses $A$ and $A^\top$.
- Extend it to multiple views as $y_i = D_i B_i W_i x + n_i$, with warp $W_i$, blur $B_i$, and sampling $D_i$. Explain what changes for RAW versus processed RGB.
- The standard benchmark degradations: BI (bicubic downsampling), BD (Gaussian blur, then downsampling), and DN (downsampling plus noise).
- Compare a known bicubic degradation, a known blur-plus-downsampling pipeline, and an unknown real camera or Internet pipeline.
- The camera pipeline (ISP): demosaicing, white balance, denoising, sharpening, tone mapping, and JPEG. These steps make real degradations nonlinear and spatially varying.

**Lab.** Build selectable blur, downsampling, noise, and JPEG stages and inspect how their ordering changes the LR image.

**Read.** [Elad & Feuer (IEEE TIP 1997)](https://doi.org/10.1109/83.650118) · [Liu et al. (TPAMI 2022)](https://arxiv.org/abs/2107.03055)

### [4. The inverse problem & taxonomy](../01-image-formation/04-inverse-problem.md)

**Q:** If many HR images explain the same LR image, what does it mean to 'solve' super-resolution?

- Ill-posedness (existence, uniqueness, stability), underdetermination, and identifiability.
- The null space of the degradation operator. Every HR estimate is a part fixed by the LR image plus a part the LR image cannot see; super-resolution is about filling in the second part.
- Reconstruction error, data consistency, and an image prior. Treat the degradation operator and the prior as separate modeling choices.
- The Bayesian view: posterior ∝ likelihood × prior. There are three ways to answer: the posterior mean (MMSE, safe but blurry), the posterior mode (MAP), and a posterior sample (sharp but possibly invented). This explains why PSNR-trained CNNs, GANs, and diffusion models behave so differently.
- Single-image SR (SISR), multi-image or burst SR, and video SR. Reference-based SR (RefSR) is a separate setting with an extra exemplar.
- Known-degradation (non-blind) SR, blind SR, and real-world SR. Fixed integer scale versus arbitrary scale. Paired versus unpaired training data.
- Set expectations for ambiguity. Downsampling agreement is a useful check, and distinct HR candidates can still satisfy it.

**Lab.** Take one LR image and construct three different HR images that all downsample back to it exactly by adding null-space components. Verify numerically, then compare them visually.

**Read.** Bertero & Boccacci (1998)

## [Part II · Traditional and pre-deep-learning methods](../02-classical/index.md)

*How did researchers use interpolation, multiple frames, priors, and patches?*

### [5. Interpolation](../02-classical/05-interpolation/index.md)

**Q:** How far can we get by only spreading the pixels we already have?

- Interpolation as convolution with a reconstruction kernel, and resizing as resampling on a new grid.
- Kernel support, separability, coordinate conventions, and boundary handling.
- Blockiness, smoothing, and ringing: the three failure modes that every kernel trades between.
- Why every SR paper still reports bicubic: a free, deterministic baseline that needs no training data.

**Lab.** Compute one bilinear pixel by hand, then produce four method outputs (nearest, bilinear, bicubic, Lanczos) from the same LR input.

**Read.** [Thévenaz, Blu & Unser (IEEE TMI 2000)](https://doi.org/10.1109/42.875199)

#### [5.1 Nearest & bilinear](../02-classical/05-interpolation/01-nearest-bilinear.md)

**Q:** What is the simplest way to fill in missing pixels, and what does it cost?

- A 1D between-sample example: nearest neighbor as a box kernel, linear interpolation as a tent kernel.
- Bilinear interpolation in 2D as two 1D passes (separability).
- Compare blockiness (nearest) with blur (bilinear) on 2D edge crops.

**Lab.** Compute one bilinear pixel by hand and check it against your library's output.

#### [5.2 Bicubic](../02-classical/05-interpolation/02-bicubic.md)

**Q:** Why does 'bicubic' give different numbers in MATLAB, Pillow, OpenCV, and PyTorch?

- Keys' cubic convolution kernel and its free parameter $a$: −0.5 in MATLAB and Pillow, −0.75 in OpenCV and PyTorch.
- Interpolation versus resizing. When downscaling, MATLAB and Pillow widen the kernel (antialiasing), OpenCV's `INTER_CUBIC` does not, and PyTorch does only with `antialias=True`.
- Overshoot and ringing near edges, and why bicubic looks sharper than bilinear.
- Why benchmark LR images are traditionally made with MATLAB's `imresize`, and how to reproduce them in Python.

**Lab.** Upscale the same LR image with four libraries; compute pairwise differences and PSNR against the HR image.

**Read.** [Keys (IEEE TASSP 1981)](https://doi.org/10.1109/TASSP.1981.1163711) · [Mitchell & Netravali (SIGGRAPH 1988)](https://doi.org/10.1145/378456.378514)

#### [5.3 Lanczos, splines & sinc](../02-classical/05-interpolation/03-lanczos-splines.md)

**Q:** If the sinc is the 'perfect' reconstruction filter, why don't we use it?

- The sinc kernel as the ideal band-limited reconstructor, and why its infinite support and slow decay cause ringing.
- Windowed sinc: Lanczos-2 and Lanczos-3.
- B-spline interpolation with prefiltering, and the sharpness–ringing–aliasing trade-off.

**Lab.** Plot the kernels and their frequency responses side by side; upscale a fine-stripe pattern with each.

**Read.** [Unser (IEEE Signal Processing Magazine 1999)](https://doi.org/10.1109/79.799930)

#### [5.4 Edge-directed interpolation](../02-classical/05-interpolation/04-edge-directed.md)

**Q:** Can interpolation follow edges instead of blurring across them?

- New edge-directed interpolation (NEDI): estimate local covariance at low resolution and reuse it at high resolution.
- Edge-guided interpolation by directional filtering and data fusion.
- Unsharp masking and optional wavelet- or frequency-domain sharpening as classical single-image variants. They boost contrast, not information.

**Lab.** Compare NEDI and bicubic on diagonal edges and text; mark where each produces jaggies or ringing.

**Read.** [Li & Orchard (IEEE TIP 2001)](https://doi.org/10.1109/83.951537) · [Zhang & Wu (IEEE TIP 2006)](https://doi.org/10.1109/TIP.2006.877407)

### [6. Measuring quality: PSNR & SSIM](../02-classical/06-first-metrics.md)

**Q:** How do we tell, with a number, whether one upscaled image is better than another?

- MAE, MSE, and PSNR. Work through PSNR for one tiny example and show how the pixel range changes the formula.
- SSIM: luminance, contrast, and structure terms, window size, and why SSIM and PSNR can disagree.
- A preview of benchmark conventions (Y channel, border shave, rounding to 8 bits), just enough to compare interpolation methods fairly. The full protocol comes in Part V.
- Limits: very different distortions can have identical MSE.

**Lab.** Implement PSNR and SSIM yourself, compare against scikit-image, and score nearest, bilinear, bicubic, and Lanczos on the clean ×4 pair.

**Read.** [Wang, Bovik, Sheikh & Simoncelli (IEEE TIP 2004)](https://doi.org/10.1109/TIP.2003.819861) · [Wang & Bovik (IEEE Signal Processing Magazine 2009)](https://doi.org/10.1109/MSP.2008.930649)

### [7. Multi-frame reconstruction](../02-classical/07-multiframe-reconstruction.md)

**Q:** Can several slightly shifted low-resolution photos contain more detail than any one of them?

- Start with the often-cited 1984 work of Tsai and Huang on multi-frame reconstruction using the Fourier domain.
- Subpixel shifts and complementary samples. Identical frames help average independent noise, while suitably shifted observations may add spatial information.
- Follow registration → mapping to a common grid → fusion → reconstruction. Aliasing relationships, registration accuracy, and the assumptions behind frequency-domain reconstruction (global translation, shift-invariant blur).
- Image registration basics: phase correlation and Lucas–Kanade with subpixel accuracy.
- Noise and blur in the frequency domain (Kim, Bose & Valenzuela 1990), and why spatial-domain methods took over.

**Lab.** Generate complementary samples from a small HR grid, recover the grid from several shifted frames, then repeat with an alignment error.

**Read.** [Tsai & Huang (Advances in Computer Vision and Image Processing 1984)](https://cir.nii.ac.jp/crid/1570291226289224960?lang=en) · [Park, Park & Kang (IEEE Signal Processing Magazine 2003)](https://ieeexplore.ieee.org/document/1203207) · [Kim, Bose & Valenzuela (IEEE TASSP 1990)](https://doi.org/10.1109/29.56062)

### [8. Spatial-domain reconstruction](../02-classical/08-spatial-reconstruction/index.md)

**Q:** How do we turn 'the estimate must explain every observation' into an algorithm?

- Derive the shared optimization view $\hat{x}=\arg\min_x \left[\lVert Ax-y\rVert^2+\lambda R(x)\right]$ and place every method in this chapter on it.
- Why spatial-domain methods replaced frequency-domain ones: general motion, spatially varying blur, and easy inclusion of priors.
- Compare the methods by data term, prior, and optimizer.

#### [8.1 Iterative back-projection](../02-classical/08-spatial-reconstruction/01-ibp.md)

**Q:** If the estimate doesn't explain the observations, can we push the error back into it?

- Explain IBP through a repeatable loop: degrade the current estimate, compare it with the observations, and back-project the residual.
- The back-projection kernel, convergence, and noise amplification.
- IBP as gradient descent on the data term, and why it needs a good initialization and a stopping rule.

**Lab.** Implement IBP on the shifted-frames example; plot the residual per iteration with and without noise.

**Read.** [Irani & Peleg (CVGIP: Graphical Models and Image Processing 1991)](https://www.cse.unr.edu/~bebis/CS791E/FinalPresPapers/ResolutionIrani.pdf)

#### [8.2 Projection onto convex sets](../02-classical/08-spatial-reconstruction/02-pocs.md)

**Q:** Can we describe the answer as 'anything that satisfies all these constraints'?

- Constraint sets: data consistency per observation, amplitude bounds, and smoothness.
- Alternating projections, and why convexity guarantees convergence to a point in the intersection when it is non-empty.
- Strengths (constraints are easy to add) and weaknesses (no unique solution, slow convergence).

**Read.** [Stark & Oskoui (JOSA A 1989)](https://doi.org/10.1364/JOSAA.6.001715)

#### [8.3 MAP estimation & regularization](../02-classical/08-spatial-reconstruction/03-map-regularization.md)

**Q:** How do assumptions about natural images turn an ill-posed problem into a solvable one?

- Regularized least squares and Tikhonov regularization; the closed-form solution and its link to Wiener filtering.
- The probabilistic reading: data term = negative log-likelihood, regularizer = negative log-prior. Robust data terms for outliers.
- Edge-preserving priors: Huber–Markov random fields and total variation (TV).
- Choosing the regularization weight $\lambda$: the L-curve and the discrepancy principle.
- Optimizers: gradient descent, conjugate gradient, and proximal methods.

**Lab.** Solve the same ×2 problem with no prior, a Tikhonov prior, and a TV prior; sweep $\lambda$ and plot PSNR.

**Read.** [Schultz & Stevenson (IEEE TIP 1996)](https://doi.org/10.1109/83.503915) · [Rudin, Osher & Fatemi (Physica D 1992)](https://doi.org/10.1016/0167-2789(92)90242-F)

#### [8.4 Robust multi-frame SR](../02-classical/08-spatial-reconstruction/04-robust-multiframe.md)

**Q:** What happens when some frames are misaligned or contain outliers?

- L1 data terms and the median: robustness to registration errors and moving objects.
- Shift-and-add as a fast fusion step, followed by deblurring.
- Bilateral total variation as an edge-preserving prior.

**Lab.** Corrupt one of the shifted frames with a wrong shift; compare L2 and L1 reconstructions.

**Read.** [Farsiu, Robinson, Elad & Milanfar (IEEE TIP 2004)](https://pubmed.ncbi.nlm.nih.gov/15462143/)

#### [8.5 Motion-free reconstruction](../02-classical/08-spatial-reconstruction/05-motion-free.md)

**Q:** Can we fuse frames without estimating motion precisely?

- Kernel regression for image reconstruction, and steering kernels that follow local edges.
- Generalizing nonlocal means to super-resolution: fuse similar patches across frames instead of registering whole frames.
- These patch-similarity ideas return later in self-similarity SR, non-local attention, and burst SR.

**Read.** [Takeda, Farsiu & Milanfar (IEEE TIP 2007)](https://doi.org/10.1109/TIP.2006.888330) · [Protter, Elad, Takeda & Milanfar (IEEE TIP 2009)](https://doi.org/10.1109/TIP.2008.2008067)

### [9. Priors & the limits of reconstruction](../02-classical/09-priors-and-limits.md)

**Q:** How far can reconstruction go on its own, and why did the field turn to learning?

- Compare smoothness, edge-preserving total variation (TV), and robust priors. Introduce the role of the regularization weight.
- Single-image edge priors: the gradient profile prior and imposed edge statistics.
- Baker and Kanade: as magnification grows, reconstruction constraints carry less and less information. 'Hallucination' from recognition-based priors.
- Lin and Shum: fundamental limits of reconstruction-based SR under local translation.
- The conclusion that motivates the rest of Part II: large magnifications need priors learned from data.

**Lab.** Run your MAP solver at ×2, ×4, and ×8 on the shifted-frames example and plot the error against scale.

**Read.** [Baker & Kanade (TPAMI 2002)](https://doi.org/10.1109/TPAMI.2002.1033210) · [Lin & Shum (TPAMI 2004)](https://doi.org/10.1109/TPAMI.2004.1261081) · [Sun, Xu & Shum (CVPR 2008)](https://doi.org/10.1109/CVPR.2008.4587659) · [Fattal (ACM TOG (SIGGRAPH) 2007)](https://doi.org/10.1145/1276377.1276496)

### [10. Example-based SR](../02-classical/10-example-based/index.md)

**Q:** If one image doesn't contain enough information, can other images lend us their details?

- Define an image patch and an LR–HR patch pair. Explain patch matching, transferring candidate HR detail, overlapping patches, and combining their estimates.
- Compare external examples from a training set with internal recurrence of patterns across positions and scales in the input image.
- Class-specific priors: face hallucination as the first example-based SR (revisited in Chapter 46).

**Lab.** Show when patch recurrence can help with repeated textures and when unfamiliar structures create poor matches.

**Read.** [Baker & Kanade (IEEE FG 2000)](https://doi.org/10.1109/AFGR.2000.840616)

#### [10.1 Example-based SR (Freeman)](../02-classical/10-example-based/01-freeman-markov.md)

**Q:** Can a dictionary of LR–HR patch pairs fill in missing high frequencies?

- Training data: band-pass LR patches paired with high-frequency HR patches, with contrast normalization.
- The Markov network: each patch must match its input and agree with its neighbors. The fast one-pass algorithm.
- Why it hallucinates plausible but sometimes wrong texture.

**Read.** [Freeman, Jones & Pasztor (IEEE Computer Graphics and Applications 2002)](https://doi.org/10.1109/38.988747)

#### [10.2 Neighbor embedding](../02-classical/10-example-based/02-neighbor-embedding.md)

**Q:** Can a new patch be written as a weighted mix of its nearest training patches?

- Locally linear embedding intuition: LR and HR patch manifolds share local geometry.
- Compute reconstruction weights from K nearest LR neighbors and apply them to the HR neighbors.
- Nonnegative neighbor embedding, the paper that introduced the Set5 benchmark.

**Read.** [Chang, Yeung & Xiong (CVPR 2004)](https://doi.org/10.1109/CVPR.2004.1315043) · [Bevilacqua et al. (BMVC 2012)](https://doi.org/10.5244/C.26.135)

#### [10.3 Internal self-similarity](../02-classical/10-example-based/03-self-similarity.md)

**Q:** Can an image super-resolve itself using its own repeated patterns?

- Patch recurrence within and across scales: classical and example-based constraints in one framework.
- Local self-examples for fast image and video upscaling.
- Transformed self-exemplars for urban scenes with perspective, the paper that introduced Urban100.

**Lab.** Search a downscaled copy of an image for matches to each patch; visualize where good matches exist.

**Read.** [Glasner, Bagon & Irani (ICCV 2009)](https://pages.cs.wisc.edu/~dyer/cs534/papers/super-resolution2009.pdf) · [Freedman & Fattal (ACM TOG 2011)](https://doi.org/10.1145/1944846.1944852) · [Huang, Singh & Ahuja (CVPR 2015)](https://openaccess.thecvf.com/content_cvpr_2015/html/Huang_Single_Image_Super-Resolution_2015_CVPR_paper.html)

### [11. Sparse coding & regression](../02-classical/11-sparse-coding-regression/index.md)

**Q:** How can we learn a compact mapping from LR patches to HR patches, and make it fast?

- The progression from coupled dictionaries to precomputed regressors to learned filters. Each step trades flexibility for speed.
- Compare four possible sources of information or assumptions before introducing deep learning: extra observations, handcrafted priors, external examples, and internal recurrence.
- Why SRCNN later described itself as a sparse-coding pipeline turned into a CNN.

#### [11.1 Sparse coding](../02-classical/11-sparse-coding-regression/01-sparse-coding.md)

**Q:** If every patch is a sparse combination of dictionary atoms, can LR and HR patches share the same code?

- Coupled LR/HR dictionaries trained jointly, and sparse coefficients that transfer between them.
- Solving for the code (L1 minimization) and enforcing global consistency with back-projection.
- Zeyde et al.'s faster simplification (K-SVD and OMP), the paper that introduced Set14.
- The T91 training set and the gradient features that became standard.

**Read.** [Yang, Wright, Huang & Ma (IEEE TIP 2010)](https://pubmed.ncbi.nlm.nih.gov/20483687/) · [Zeyde, Elad & Protter (Curves and Surfaces 2010)](https://doi.org/10.1007/978-3-642-27413-8_47)

#### [11.2 ANR & A+](../02-classical/11-sparse-coding-regression/02-anr-aplus.md)

**Q:** Can we precompute a small regressor per dictionary atom and skip sparse coding at test time?

- Kernel ridge regression for SR as a precursor.
- Anchored neighborhood regression: one ridge regressor per anchor atom, precomputed offline.
- A+: learn the regressors from training samples near each anchor. Speed and quality versus sparse coding.

**Lab.** Implement a tiny ANR on T91 patches and compare it against bicubic on Set5.

**Read.** [Timofte, De Smet & Van Gool (ICCV 2013)](https://openaccess.thecvf.com/content_iccv_2013/html/Timofte_Anchored_Neighborhood_Regression_2013_ICCV_paper.html) · [Timofte, De Smet & Van Gool (ACCV 2014)](https://doi.org/10.1007/978-3-319-16817-3_8) · [Kim & Kwon (TPAMI 2010)](https://doi.org/10.1109/TPAMI.2010.25)

#### [11.3 Super-resolution forests](../02-classical/11-sparse-coding-regression/03-sr-forests.md)

**Q:** Can a random forest route each patch to the right local linear regressor?

- Random regression forests with linear models in the leaves.
- Why trees give a fast, data-dependent partition of patch space.
- Comparison with A+ in speed and quality.

**Read.** [Schulter, Leistner & Bischof (CVPR 2015)](https://openaccess.thecvf.com/content_cvpr_2015/html/Schulter_Fast_and_Accurate_2015_CVPR_paper.html)

#### [11.4 RAISR](../02-classical/11-sparse-coding-regression/04-raisr.md)

**Q:** How did learned filters reach phone users before deep SR could run on phones?

- Hashing patches by gradient angle, strength, and coherence.
- Learning one small filter per hash bucket by least squares.
- Census-transform blending to suppress artifacts, and deployment considerations.

**Read.** [Romano et al. (IEEE TCI 2017)](https://arxiv.org/abs/1606.01299)

## [Part III · Deep learning foundations](../03-dl-foundations/index.md)

*How does a network learn to reconstruct a larger image?*

### [12. Neural networks in one chapter](../03-dl-foundations/12-neural-networks.md)

**Q:** What is a neural network, and how does it learn from examples?

- Neurons, linear layers, nonlinearities, and multilayer perceptrons.
- Loss functions, gradient descent, and stochastic gradient descent.
- Backpropagation as the chain rule, and autograd in PyTorch.
- Overfitting and generalization; training, validation, and test sets.
- PyTorch tensors: shapes (B × C × H × W), dtypes, and devices.

**Lab.** Train a tiny MLP that maps a 3 × 3 LR patch to the HR pixels at its center, a learned interpolator, and compare it with bicubic.

**Read.** [Goodfellow, Bengio & Courville (MIT Press 2016)](https://www.deeplearningbook.org/) · [Zhang, Lipton, Li & Smola (online book)](https://d2l.ai/)

### [13. CNN concepts SR uses](../03-dl-foundations/13-cnn-concepts.md)

**Q:** Which convolutional building blocks appear in every SR network, and why?

- Convolution as a learned spatial filter, feature maps, channels, activation functions (ReLU, PReLU, LeakyReLU, GELU), stride, padding, and receptive field.
- Parameter counts and FLOPs or MACs. The difference between theoretical and effective receptive field.
- Skip connections and residual learning.
- Normalization layers, and why many SR networks remove batch normalization.
- Padding modes and border artifacts.

**Lab.** Trace the tensor shapes of a small SR network on a single image patch. Count its parameters and MACs by hand, then check with a profiler.

**Read.** [Dumoulin & Visin (2016)](https://arxiv.org/abs/1603.07285) · [He et al. (CVPR 2016)](https://arxiv.org/abs/1512.03385) · [Luo et al. (NeurIPS 2016)](https://arxiv.org/abs/1701.04128)

### [14. Training an SR model](../03-dl-foundations/14-training.md)

**Q:** What does a complete, correct SR training pipeline look like?

- Create aligned LR/HR training pairs, extract paired crops, apply paired augmentation (flips and 90° rotations), and split by image or scene before patch extraction.
- Forward pass, backpropagation, optimizer (Adam), learning rate and schedules, checkpoints, validation, and inference.
- Start with L1, L2, and Charbonnier loss. Explain how the objective influences averaged detail, smoothness, and convergence. Reserve feature and adversarial losses for Part VI.
- Practical details: on-the-fly LR generation, patch and batch size, warm-up, an exponential moving average (EMA) of the weights, mixed precision, and gradient clipping.
- Full-image inference, tiling, and geometric self-ensemble (×8), the '+' in names such as EDSR+.
- Training frameworks: BasicSR and KAIR.

**Lab.** Overfit one small batch as a pipeline check, then train on many images and evaluate on held-out scenes.

**Read.** [Zhao et al. (IEEE TCI 2017)](https://arxiv.org/abs/1511.08861) · [Timofte et al. (CVPR 2016)](https://arxiv.org/abs/1511.02228) · [Zhang (GitHub)](https://github.com/cszn/KAIR)

### [15. Where & how to upsample](../03-dl-foundations/15-upsampling-layers.md)

**Q:** Should a network upsample at the start, at the end, gradually, or back and forth?

- Compare pre-upsampling, late upsampling, progressive upsampling, and iterative up/down projection, and their cost on the LR versus HR grid.
- Resize-and-convolve, transposed convolution, learned subpixel convolution (PixelShuffle), and a skip from an upsampled LR input.
- Draw the PixelShuffle transformation from $Cr^2 \times H \times W$ to $C \times rH \times rW$.
- Checkerboard and periodic artifacts, ICNR initialization, and boundary effects.

**Lab.** Implement PixelShuffle with reshape and permute and check it against PyTorch. Visualize checkerboard artifacts from a randomly initialized transposed convolution.

**Read.** [Odena, Dumoulin & Olah (Distill 2016)](https://distill.pub/2016/deconv-checkerboard/) · [Aitken et al. (2017)](https://arxiv.org/abs/1707.02937)

## [Part IV · CNN architectures for super-resolution](../04-cnn-architectures/index.md)

*Why did later CNNs use new upsampling and feature extraction designs?*

### [16. SRCNN](../04-cnn-architectures/16-srcnn.md)

**Q:** Can one small CNN learn the whole patch-based pipeline end to end?

- Follow bicubic enlargement, patch-feature extraction, nonlinear feature mapping, and HR reconstruction.
- Connect each stage to the earlier example-based and sparse-coding pipeline.
- Training details: T91 sub-images, MSE loss, the Y channel, and why deeper SRCNNs were hard to train at the time.
- The cost of running learned convolutions on the enlarged grid.

**Lab.** Train a small SRCNN and compare it against bicubic using the same input and metric implementation.

**Read.** [Dong, Loy, He & Tang (ECCV 2014)](https://mlanthology.org/eccv/2014/dong2014eccv-learning/) · [Dong, Loy, He & Tang (TPAMI 2016)](https://pubmed.ncbi.nlm.nih.gov/26761735/)

### [17. Deeper & faster CNNs](../04-cnn-architectures/17-deeper-faster/index.md)

**Q:** Once SRCNN worked, how did researchers make networks both deeper and cheaper?

- Two directions that met in later designs: depth (more capacity) and LR-space computation (less cost).
- Compare depth, parameter counts, computation on LR versus HR grids, and output artifacts.

#### [17.1 VDSR](../04-cnn-architectures/17-deeper-faster/01-vdsr.md)

**Q:** Why does predicting only the missing detail make a 20-layer network trainable?

- Deeper features (20 layers of 3 × 3 convolutions) and global image residual learning.
- High learning rates with adjustable gradient clipping.
- One network for several scales by training on mixed scale factors.

**Read.** [Kim, Lee & Lee (CVPR 2016)](https://openaccess.thecvf.com/content_cvpr_2016/html/Kim_Accurate_Image_Super-Resolution_CVPR_2016_paper.html)

#### [17.2 Recursive networks](../04-cnn-architectures/17-deeper-faster/02-recursive.md)

**Q:** Can we get depth without adding parameters by reusing the same layers?

- Weight sharing across recursions and the parameter–depth trade-off.
- DRCN: recursive supervision and skip connections to ease training.
- DRRN's recursive residual units and MemNet's gated memory blocks.
- Why recursion saves parameters but not computation.

**Read.** [Kim et al. (CVPR 2016)](https://arxiv.org/abs/1511.04491) · [Tai, Yang & Liu (CVPR 2017)](https://openaccess.thecvf.com/content_cvpr_2017/html/Tai_Image_Super-Resolution_via_CVPR_2017_paper.html) · [Tai et al. (ICCV 2017)](https://arxiv.org/abs/1708.02209)

#### [17.3 FSRCNN](../04-cnn-architectures/17-deeper-faster/03-fsrcnn.md)

**Q:** What if the network only upsampled at the very end?

- Feature extraction and mapping in LR space, followed by a learned transposed convolution.
- Shrinking and expanding layers (an hourglass) to cut cost.
- Fine-tuning only the last layer to switch scale factors.

**Read.** [Dong et al. (ECCV 2016)](https://arxiv.org/abs/1608.00367)

#### [17.4 ESPCN](../04-cnn-architectures/17-deeper-faster/04-espcn.md)

**Q:** How did one rearrangement layer make real-time video SR possible?

- LR-space computation followed by subpixel convolution (PixelShuffle).
- Why subpixel convolution is equivalent to a strided transposed convolution, but cheaper.
- Real-time 1080p video SR on a 2016 GPU.

**Read.** [Shi et al. (CVPR 2016)](https://openaccess.thecvf.com/content_cvpr_2016/papers/Shi_Real-Time_Single_Image_CVPR_2016_paper.pdf)

### [18. Residual & dense backbones](../04-cnn-architectures/18-residual-dense/index.md)

**Q:** Which backbone designs let SR networks scale to dozens of blocks and millions of parameters?

- From plain stacks to residual and dense connectivity.
- Batch normalization choices and residual scaling.
- The benchmark degradations BI, BD, and DN popularized by RDN.

**Lab.** Train an EDSR-style baseline, then measure the effect of adding or removing one architectural component.

#### [18.1 SRResNet](../04-cnn-architectures/18-residual-dense/01-srresnet.md)

**Q:** What happens when ResNet's residual blocks are brought to SR?

- Residual blocks with batch normalization, a global skip, and PixelShuffle upsampling.
- SRResNet as the PSNR-oriented generator inside SRGAN (Chapter 26).

**Read.** [Ledig et al. (CVPR 2017)](https://openaccess.thecvf.com/content_cvpr_2017/html/Ledig_Photo-Realistic_Single_Image_CVPR_2017_paper.html)

#### [18.2 EDSR & MDSR](../04-cnn-architectures/18-residual-dense/02-edsr-mdsr.md)

**Q:** Why did removing batch normalization make SR networks better?

- Removing batch normalization, residual scaling, and the L1 loss.
- Scaling width and depth; pretraining at ×2 to initialize ×3 and ×4.
- MDSR: a multiscale design with a shared body and scale-specific heads.
- Geometric self-ensemble (EDSR+) and the NTIRE 2017 win.

**Read.** [Lim et al. (CVPRW 2017)](https://openaccess.thecvf.com/content_cvpr_2017_workshops/w12/html/Lim_Enhanced_Deep_Residual_CVPR_2017_paper.html)

#### [18.3 RDN](../04-cnn-architectures/18-residual-dense/03-rdn.md)

**Q:** Can every layer see every earlier layer's features?

- Dense feature reuse in residual dense blocks, and contiguous memory.
- Local and global feature fusion.
- SRDenseNet as a precursor.

**Read.** [Zhang et al. (CVPR 2018)](https://openaccess.thecvf.com/content_cvpr_2018/html/Zhang_Residual_Dense_Network_CVPR_2018_paper.html) · [Tong, Li, Liu & Gao (ICCV 2017)](https://openaccess.thecvf.com/content_ICCV_2017/papers/Tong_Image_Super-Resolution_Using_ICCV_2017_paper.pdf)

### [19. Attention inside CNNs](../04-cnn-architectures/19-attention-cnns/index.md)

**Q:** Can a network learn which features and which locations deserve more weight?

- Channel attention, spatial attention, and non-local attention: what each one reweights.
- Compare channel attention with the spatial token interactions introduced later by transformers.

#### [19.1 RCAN](../04-cnn-architectures/19-attention-cnns/01-rcan.md)

**Q:** How do you train a 400-layer SR network, and which channels should it trust?

- Residual-in-residual structure: residual groups with long and short skip connections.
- Channel attention (squeeze-and-excitation) to reweight feature channels.
- Why very deep networks help most at ×4 and ×8.

**Read.** [Zhang et al. (ECCV 2018)](https://www.ecva.net/papers/eccv_2018/papers_ECCV/html/Yulun_Zhang_Image_Super-Resolution_Using_ECCV_2018_paper.php)

#### [19.2 SAN & HAN](../04-cnn-architectures/19-attention-cnns/02-san-han.md)

**Q:** Can richer statistics, or attention across layers, improve on channel attention?

- SAN: second-order (covariance) channel attention and non-locally enhanced residual groups.
- HAN: layer attention and channel–spatial attention across the whole network.

**Read.** [Dai et al. (CVPR 2019)](https://openaccess.thecvf.com/content_CVPR_2019/html/Dai_Second-Order_Attention_Network_for_Single_Image_Super-Resolution_CVPR_2019_paper.html) · [Niu et al. (ECCV 2020)](https://arxiv.org/abs/2008.08767)

#### [19.3 Non-local attention](../04-cnn-architectures/19-attention-cnns/03-non-local.md)

**Q:** Can the network search the whole image for similar patches, as Glasner et al. did by hand?

- Non-local operations: every position attends to every other position.
- Cross-scale non-local attention as learned internal patch recurrence.
- Non-local sparse attention: hashing to make it affordable.
- This chapter is the bridge to the transformers of Part VII.

**Read.** [Mei et al. (CVPR 2020)](https://arxiv.org/abs/2006.01424) · [Mei, Fan & Zhou (CVPR 2021)](https://openaccess.thecvf.com/content/CVPR2021/html/Mei_Image_Super-Resolution_With_Non-Local_Sparse_Attention_CVPR_2021_paper.html)

### [20. Progressive & feedback networks](../04-cnn-architectures/20-progressive-feedback/index.md)

**Q:** Should a network reach ×8 in one jump, in steps, or by repeatedly correcting itself?

- Progressive scaling, learned back-projection, and feedback through recurrent states.
- Connect learned back-projection to classical iterative back-projection (Chapter 8).

#### [20.1 LapSRN](../04-cnn-architectures/20-progressive-feedback/01-lapsrn.md)

**Q:** Can we predict detail one ×2 step at a time?

- Progressive ×2 stages that predict Laplacian-pyramid residuals.
- Charbonnier loss and deep supervision at every level.
- Parameter sharing across pyramid levels.

**Read.** [Lai et al. (CVPR 2017)](https://arxiv.org/abs/1704.03915)

#### [20.2 DBPN](../04-cnn-architectures/20-progressive-feedback/02-dbpn.md)

**Q:** What if iterative back-projection's up/down loop were learned?

- Up- and down-projection units with error feedback.
- Iterative up/down feature refinement and dense connections between stages.
- Why DBPN is strongest at ×8.

**Read.** [Haris et al. (CVPR 2018)](https://arxiv.org/abs/1803.02735)

#### [20.3 SRFBN](../04-cnn-architectures/20-progressive-feedback/03-srfbn.md)

**Q:** Can high-level outputs feed back to refine low-level features?

- A recurrent feedback block whose hidden state carries high-level information back.
- Curriculum learning for complex degradations.

**Read.** [Li et al. (CVPR 2019)](https://arxiv.org/abs/1903.09814)

### [21. Lightweight & mobile SR](../04-cnn-architectures/21-lightweight/index.md)

**Q:** How small and fast can an SR network be before quality collapses?

- Speed versus fidelity: parameters, FLOPs, activations, and measured latency are different budgets.
- Recursive or shared blocks, feature distillation, multi-scale heads, re-parameterization, and attention-free designs.
- Match a failure or resource limitation with the architectural choice designed to address it.

**Read.** [Ren et al. (CVPRW 2024)](https://arxiv.org/abs/2404.10343)

#### [21.1 CARN](../04-cnn-architectures/21-lightweight/01-carn.md)

**Q:** How can multi-level connections keep a small network accurate?

- Cascading connections at local and global levels.
- Group convolution and weight sharing for a mobile variant.

**Read.** [Ahn et al. (ECCV 2018)](https://arxiv.org/abs/1803.08664)

#### [21.2 Feature distillation family](../04-cnn-architectures/21-lightweight/02-distillation.md)

**Q:** Can a network keep only part of its features at each step and still be accurate?

- Information distillation: split channels, keep some, and refine the rest (IDN → IMDN).
- Residual feature distillation (RFDN) and its AIM 2020 win.
- RLFN: dropping the multi-branch design for runtime, and its NTIRE 2022 win.

**Read.** [Hui et al. (CVPR 2018)](https://arxiv.org/abs/1803.09454) · [Hui et al. (ACM MM 2019)](https://arxiv.org/abs/1909.11856) · [Liu et al. (ECCVW 2020)](https://arxiv.org/abs/2009.11551) · [Kong et al. (CVPRW 2022)](https://arxiv.org/abs/2205.07514)

#### [21.3 Re-parameterization](../04-cnn-architectures/21-lightweight/03-reparameterization.md)

**Q:** Can we train a rich multi-branch block and deploy it as a single convolution?

- Merging parallel linear branches into one kernel after training.
- The edge-oriented convolution block (ECBSR) for real-time mobile SR.
- Quantization-friendliness and the Mobile AI challenges.

**Read.** [Zhang, Zeng & Zhang (ACM MM 2021)](https://doi.org/10.1145/3474085.3475291) · [Ignatov et al. (CVPRW 2021)](https://arxiv.org/abs/2105.07825)

#### [21.4 SAFMN, SPAN & beyond](../04-cnn-architectures/21-lightweight/04-modern-efficient.md)

**Q:** What do the newest efficient models do differently?

- Spatially adaptive feature modulation as a lightweight alternative to attention.
- Parameter-free attention (SPAN) and its NTIRE 2024 win.
- How to read challenge leaderboards: runtime, FLOPs, parameters, and PSNR thresholds.

**Read.** [Sun et al. (ICCV 2023)](https://arxiv.org/abs/2302.13800) · [Wan et al. (CVPRW 2024)](https://arxiv.org/abs/2311.12770)

## [Part V · Datasets, metrics, and reproducible evaluation](../05-evaluation/index.md)

*How do we compare methods fairly?*

### [22. Datasets & benchmarks](../05-evaluation/22-datasets.md)

**Q:** Which images do SR models learn from and get tested on, and what hidden assumptions come with them?

- Training, validation, and test splits. DIV2K and Flickr2K (together DF2K) for training; Set5, Set14, BSD100, Urban100, and Manga109 as common evaluation collections.
- Where each test set came from: Set5 (2012), Set14 (2010), BSD100 (2001), Urban100 (2015), and Manga109 (2015–2017).
- Earlier and newer training sets: T91, General100, BSD200, OST, DIV8K, and LSDIR.
- Synthetic paired data, carefully captured and aligned real pairs (RealSR, DRealSR, City100, SR-RAW), and unpaired real photos (RealSRSet, RealLQ250).
- A preview of domain datasets: faces (FFHQ), text (TextZoom), video (REDS, Vimeo-90K, Vid4), and bursts (BurstSR).
- Document split provenance, resize implementation, scale, seed, preprocessing, image alignment, and licensing before publishing benchmark examples.

**Read.** [Timofte et al. (CVPRW 2017)](https://openaccess.thecvf.com/content_cvpr_2017_workshops/w12/html/Timofte_NTIRE_2017_Challenge_CVPR_2017_paper.html) · [Agustsson & Timofte (CVPRW 2017)](https://openaccess.thecvf.com/content_cvpr_2017_workshops/w12/html/Agustsson_NTIRE_2017_Challenge_CVPR_2017_paper.html) · [Cai et al. (ICCV 2019)](https://openaccess.thecvf.com/content_ICCV_2019/papers/Cai_Toward_Real-World_Single_Image_Super-Resolution_A_New_Benchmark_and_a_ICCV_2019_paper.pdf) · [Li et al. (CVPRW 2023)](https://openaccess.thecvf.com/content/CVPR2023W/NTIRE/html/Li_LSDIR_A_Large_Scale_Dataset_for_Image_Restoration_CVPRW_2023_paper.html) · [Martin et al. (ICCV 2001)](https://doi.org/10.1109/ICCV.2001.937655) · [Matsui et al. (Multimedia Tools and Applications 2017)](https://arxiv.org/abs/1510.04389)

### [23. Quality metrics in depth](../05-evaluation/23-metrics.md)

**Q:** What does each metric actually reward, and when does it mislead?

- **Paired fidelity.** MAE, MSE, PSNR, SSIM, and MS-SSIM, and the implementation differences between libraries.
- **Perceptual comparison.** LPIPS and DISTS for paired feature-space comparison. Distribution-level metrics such as FID and KID, and why an aggregate score has limited meaning on a tiny set.
- **Unpaired assessment.** Cautious use of no-reference metrics (NIQE, BRISQUE, Ma, PI, and learned scorers such as MUSIQ, MANIQA, CLIP-IQA, TOPIQ, and Q-Align) alongside user preference studies, source consistency checks, and inspected crops.
- **Efficiency.** Parameters, MACs or FLOPs with the counting convention, inference latency, peak memory, input and output sizes, hardware, and precision. Distinguish measured speed from theoretical work.

**Lab.** Score bicubic, a PSNR-oriented CNN, and a GAN-based model with pyiqa on the same crops. Find a case where the metrics disagree with your eyes.

**Read.** [Zhang et al. (CVPR 2018)](https://arxiv.org/abs/1801.03924) · [Ding et al. (TPAMI 2022)](https://arxiv.org/abs/2004.07728) · [Mittal, Soundararajan & Bovik (IEEE SPL 2013)](https://doi.org/10.1109/LSP.2012.2227726) · [Ma et al. (CVIU 2017)](https://arxiv.org/abs/1612.05890) · [Wu et al. (ICML 2024)](https://arxiv.org/abs/2312.17090)

### [24. A reproducible protocol](../05-evaluation/24-protocol.md)

**Q:** Why do two papers report different PSNR for the same model, and how do we avoid that?

- Fix degradation, test splits, scale, image range, cropping or border shave, and RGB or Y-channel evaluation. Record the exact color conversion and whether PSNR is averaged across images or derived from pooled errors.
- Generate LR images the same way as the papers you compare with (usually MATLAB-style bicubic), and round and clip outputs to 8 bits before scoring.
- Inspect smooth regions, text, line patterns, faces, and repetitive textures at matching zoom. Record ringing, oversharpening, texture hallucination, and tiling seams.
- Report fidelity and perceptual measures together when both matter. Include data consistency checks, failure cases, training budget, self-ensemble use, and controlled ablations.

**Lab.** Run bicubic, SRCNN, and a stronger CNN under one metric script, then change only the protocol and explain how the reported score changes.

**Read.** [Wang, Chen & Hoi (TPAMI 2021)](https://pubmed.ncbi.nlm.nih.gov/32217470/) · [Yang et al. (IEEE TMM 2019)](https://arxiv.org/abs/1808.03344)

## [Part VI · Perceptual and real-world super-resolution](../06-perceptual-real-world/index.md)

*How do we handle natural-looking detail and unknown degradations?*

### [25. Why PSNR-optimal looks blurry](../06-perceptual-real-world/25-perception-distortion.md)

**Q:** Why does minimizing pixel error produce smooth results, and what is the price of realism?

- Explain why averaging several plausible details looks smooth: the MMSE estimate from Chapter 4, seen in real outputs.
- The perception–distortion trade-off: no method can be both optimally accurate and perfectly natural-looking.
- The PIRM 2018 challenge: evaluating methods in perception–distortion regions with the Perceptual Index.

**Lab.** Average ten plausible HR textures that share one LR image. Measure the PSNR of the average and of each sample, then compare them visually.

**Read.** [Blau & Michaeli (CVPR 2018)](https://openaccess.thecvf.com/content_cvpr_2018/html/Blau_The_Perception-Distortion_Tradeoff_CVPR_2018_paper.html) · [Blau et al. (ECCVW 2018)](https://arxiv.org/abs/1809.07517)

### [26. Perceptual losses & GANs](../06-perceptual-real-world/26-perceptual-gans/index.md)

**Q:** Can we train a network to produce detail that looks real, even when it is not exactly the ground truth?

- Feature-space (perceptual) losses and adversarial losses: what each one pushes the generator toward.
- Explain the generator and discriminator, adversarial training basics, and instabilities.
- Network interpolation: blending a PSNR-oriented and a GAN-trained model.

**Lab.** Compare a fidelity-oriented CNN and a GAN-based model on the same brick, hair, and printed-text crops. Mark details corresponding to the reference and plausible additions.

**Read.** [Goodfellow et al. (NeurIPS 2014)](https://arxiv.org/abs/1406.2661)

#### [26.1 Perceptual & texture losses](../06-perceptual-real-world/26-perceptual-gans/01-perceptual-loss.md)

**Q:** What if we compared images in a pretrained network's feature space instead of pixel space?

- Feature reconstruction loss with VGG features.
- Texture (Gram-matrix) loss and adversarial training in EnhanceNet.
- Which layer you match changes which detail you get.

**Read.** [Johnson et al. (ECCV 2016)](https://arxiv.org/abs/1603.08155) · [Sajjadi et al. (ICCV 2017)](https://arxiv.org/abs/1612.07919)

#### [26.2 SRGAN](../06-perceptual-real-world/26-perceptual-gans/02-srgan.md)

**Q:** Can a discriminator teach a generator what real high-frequency detail looks like?

- The SRResNet generator, the discriminator, and the combined VGG and adversarial loss.
- Mean opinion score (MOS) testing instead of PSNR.
- Typical artifacts and training instability.

**Read.** [Ledig et al. (CVPR 2017)](https://openaccess.thecvf.com/content_cvpr_2017/html/Ledig_Photo-Realistic_Single_Image_CVPR_2017_paper.html)

#### [26.3 ESRGAN](../06-perceptual-real-world/26-perceptual-gans/03-esrgan.md)

**Q:** Which architectural and training changes made GAN-based SR sharper and more stable?

- Residual-in-residual dense blocks (RRDB) without batch normalization.
- The relativistic discriminator.
- Perceptual loss on features before activation.
- Network interpolation to trade fidelity against realism, and the PIRM 2018 win.

**Read.** [Wang et al. (ECCVW 2018)](https://openaccess.thecvf.com/content_eccv_2018_workshops/w25/html/Wang_ESRGAN_Enhanced_Super-Resolution_Generative_Adversarial_Networks_ECCVW_2018_paper.html) · [Jolicoeur-Martineau (ICLR 2019)](https://arxiv.org/abs/1807.00734)

#### [26.4 Taming GAN artifacts](../06-perceptual-real-world/26-perceptual-gans/04-taming-artifacts.md)

**Q:** How do we keep the realistic texture but lose the strange artifacts?

- Semantic priors with spatial feature transforms (SFTGAN), and the OST dataset.
- Optimizing toward a learned ranker of perceptual metrics (RankSRGAN).
- Gradient guidance to preserve structure (SPSR).
- Locally discriminative learning with an artifact map (LDL).

**Read.** [Wang et al. (CVPR 2018)](https://arxiv.org/abs/1804.02815) · [Zhang et al. (ICCV 2019)](https://arxiv.org/abs/1908.06382) · [Ma et al. (CVPR 2020)](https://arxiv.org/abs/2003.13081) · [Liang et al. (CVPR 2022)](https://arxiv.org/abs/2203.09195)

### [27. Blind SR](../06-perceptual-real-world/27-blind-sr/index.md)

**Q:** What if we don't know the blur kernel or the noise that produced the LR image?

- Contrast supplying an estimated kernel or degradation condition to a network with training over many degradations and adapting to each test image.
- Why a bicubic-trained model fails on a slightly different blur (degradation mismatch).

**Lab.** Degrade a test image with unseen blur, then compare a bicubic-trained model, a degradation-conditioned model, and a self-adapting approach where feasible.

#### [27.1 SRMD](../06-perceptual-real-world/27-blind-sr/01-srmd.md)

**Q:** If we know or can estimate the kernel and noise level, how do we tell the network?

- Degradation maps: kernel PCA codes and the noise level, stretched to image size and concatenated with the input.
- One network for many degradations; non-blind SR as a building block for blind SR.

**Read.** [Zhang et al. (CVPR 2018)](https://arxiv.org/abs/1712.06116)

#### [27.2 ZSSR](../06-perceptual-real-world/27-blind-sr/02-zssr.md)

**Q:** Can a network be trained on the test image alone?

- Use ZSSR to revisit internal patch recurrence: train an image-specific CNN on downscaled copies of the input.
- Handling a known or estimated kernel at test time.
- The cost of training at inference time, and meta-learning (MZSR) to make it fast.

**Read.** [Shocher, Cohen & Irani (CVPR 2018)](https://openaccess.thecvf.com/content_cvpr_2018/html/Shocher_Zero-Shot_Super-Resolution_Using_CVPR_2018_paper.html) · [Soh et al. (CVPR 2020)](https://arxiv.org/abs/2002.12213)

#### [27.3 Kernel estimation](../06-perceptual-real-world/27-blind-sr/03-kernel-estimation.md)

**Q:** Can we recover the blur kernel from the LR image itself?

- KernelGAN: an internal GAN that finds the downscaling kernel which preserves patch statistics across scales.
- IKC: iterative kernel correction between an SR network and a kernel predictor.
- DAN: unfolding the alternating optimization of kernel and image into one network.

**Read.** [Bell-Kligler et al. (NeurIPS 2019)](https://arxiv.org/abs/1909.06581) · [Gu et al. (CVPR 2019)](https://arxiv.org/abs/1904.03377) · [Luo et al. (NeurIPS 2020)](https://arxiv.org/abs/2010.02631)

#### [27.4 Degradation representations](../06-perceptual-real-world/27-blind-sr/04-degradation-representations.md)

**Q:** Do we need the exact kernel, or only a representation that distinguishes degradations?

- Contrastive degradation representations (DASR).
- Spatially variant kernel estimation (MANet).
- Deep constrained least squares (DCLS).

**Read.** [Wang et al. (CVPR 2021)](https://arxiv.org/abs/2104.00416) · [Liang et al. (ICCV 2021)](https://arxiv.org/abs/2108.05302) · [Luo et al. (CVPR 2022)](https://arxiv.org/abs/2202.07508)

### [28. Modeling real degradations](../06-perceptual-real-world/28-real-degradations/index.md)

**Q:** How do we synthesize training data that looks like the messy images people actually have?

- Cover blur families, resize kernels, sensor and processed-image noise, JPEG compression, repeated resizing, ringing, and nonlinear camera processing.
- Explain why the training degradation distribution affects performance on real images: the synthetic-to-real gap.

**Lab.** Design a simple synthetic degradation generator, then compare its outputs with sampled real degraded images. Include ×2, ×4, and compound failure examples.

#### [28.1 BSRGAN](../06-perceptual-real-world/28-real-degradations/01-bsrgan.md)

**Q:** Can randomly shuffling blur, downsampling, noise, and JPEG cover real-world degradations?

- BSRGAN's degradation randomization: shuffled order, varied kernels, camera-sensor noise, and double JPEG.
- Training a blind ESRGAN-style model on it.

**Read.** [Zhang, Liang, Van Gool & Timofte (ICCV 2021)](https://openaccess.thecvf.com/content/ICCV2021/papers/Zhang_Designing_a_Practical_Degradation_Model_for_Deep_Blind_Image_Super-Resolution_ICCV_2021_paper.pdf)

#### [28.2 Real-ESRGAN](../06-perceptual-real-world/28-real-degradations/02-real-esrgan.md)

**Q:** Why apply the degradation pipeline twice?

- The high-order synthetic training pipeline.
- Sinc filters to simulate ringing and overshoot.
- A U-Net discriminator with spectral normalization.
- Why Real-ESRGAN became a default real-world upscaler, and where it oversmooths.

**Read.** [Wang, Xie, Dong & Shan (ICCVW 2021)](https://openaccess.thecvf.com/content/ICCV2021W/AIM/papers/Wang_Real-ESRGAN_Training_Real-World_Blind_Super-Resolution_With_Pure_Synthetic_Data_ICCVW_2021_paper.pdf)

#### [28.3 Kernel & noise injection](../06-perceptual-real-world/28-real-degradations/03-kernel-noise-injection.md)

**Q:** Can we harvest blur kernels and noise from real photos instead of inventing them?

- Estimate kernels from real images and collect noise patches from flat regions.
- Inject them when building training pairs; the NTIRE 2020 real-world SR challenge win.

**Read.** [Ji et al. (CVPRW 2020)](https://openaccess.thecvf.com/content_CVPRW_2020/html/w31/Ji_Real-World_Super-Resolution_via_Kernel_Estimation_and_Noise_Injection_CVPRW_2020_paper.html)

### [29. Other formulations](../06-perceptual-real-world/29-other-formulations/index.md)

**Q:** What if we can't simulate the degradation, or don't have paired data at all?

- Compare paired real-image supervision, synthetic-to-real generalization, unpaired or weakly supervised learning, and test-time adaptation.
- Discuss uncertainty, and record visually persuasive changes when the image is used to support a decision about the underlying scene.

#### [29.1 Capturing real pairs](../06-perceptual-real-world/29-other-formulations/01-real-pairs.md)

**Q:** Can we photograph the same scene at two resolutions and learn from the pair?

- Focal-length pairs (RealSR), city scenes (City100), RAW zoom pairs (SR-RAW), and DRealSR.
- Alignment, color and luminance mismatch, and depth-of-field differences.
- Camera-specific models and the generalization problem.

**Read.** [Zhang et al. (CVPR 2019)](https://arxiv.org/abs/1905.05169) · [Wei et al. (ECCV 2020)](https://arxiv.org/abs/2008.01928)

#### [29.2 Unpaired learning](../06-perceptual-real-world/29-other-formulations/02-unpaired.md)

**Q:** Can we learn SR from LR photos and unrelated HR photos?

- Learn the degradation first with a GAN, then train SR on the generated pairs.
- Cycle consistency: CinCGAN.
- Frequency separation for real-world SR, and unsupervised learning of the degradation.

**Read.** [Bulat et al. (ECCV 2018)](https://arxiv.org/abs/1807.11458) · [Yuan et al. (CVPRW 2018)](https://arxiv.org/abs/1809.00437) · [Fritsche et al. (ICCVW 2019)](https://arxiv.org/abs/1911.07850) · [Lugmayr et al. (ICCVW 2019)](https://arxiv.org/abs/1909.09629)

#### [29.3 Plug-and-play & unfolding](../06-perceptual-real-world/29-other-formulations/03-pnp-unfolding.md)

**Q:** Can we keep the physical observation model and learn only the prior?

- Plug-and-play: replace the proximal step of an optimizer with a learned denoiser (IRCNN, DPIR).
- Deep plug-and-play SR for arbitrary blur kernels (DPSR).
- Deep unfolding: unroll a fixed number of optimization iterations into a trainable network (USRNet).
- Connect these to the MAP framework of Chapter 8.

**Read.** [Zhang et al. (CVPR 2019)](https://arxiv.org/abs/1903.12529) · [Zhang et al. (TPAMI 2022)](https://arxiv.org/abs/2008.13751) · [Zhang et al. (CVPR 2020)](https://arxiv.org/abs/2003.10428)

### [30. Generative priors before diffusion](../06-perceptual-real-world/30-generative-priors/index.md)

**Q:** Can a pretrained generator act as the prior that fills in missing detail?

- Use a pretrained GAN or a vector-quantized codebook as the image prior.
- Explore the set of HR images that are consistent with one LR input (explorable SR).
- Bias and identity risks when the prior dominates the evidence.

**Read.** [Bahat & Michaeli (CVPR 2020)](https://arxiv.org/abs/1912.01839)

#### [30.1 PULSE & GLEAN](../06-perceptual-real-world/30-generative-priors/01-gan-priors.md)

**Q:** Can we search a GAN's latent space for an HR image that downsamples to our input?

- PULSE: latent-space search in StyleGAN for downscaling-consistent faces.
- The 2020 bias controversy: what PULSE's outputs revealed about dataset and prior bias.
- GLEAN: a generative latent bank that feeds StyleGAN features into an encoder–decoder.

**Read.** [Menon et al. (CVPR 2020)](https://arxiv.org/abs/2003.03808) · [Chan et al. (CVPR 2021)](https://arxiv.org/abs/2012.00739)

#### [30.2 Codebook priors](../06-perceptual-real-world/30-generative-priors/02-codebook-priors.md)

**Q:** Can a dictionary of learned HR feature 'words' replace hallucinated texture?

- Vector-quantized (VQGAN) codebooks learned from HR images.
- FeMaSR: matching degraded features to HR codebook entries.
- Links to codebook-based face restoration (Chapter 46).

**Read.** [Chen et al. (ACM MM 2022)](https://arxiv.org/abs/2202.13142)

## [Part VII · Transformers and modern backbones](../07-transformers/index.md)

*What does attention contribute to reconstruction?*

### [31. Attention from first principles](../07-transformers/31-attention-basics.md)

**Q:** What is self-attention, and how do we make it work on images with millions of pixels?

- Teach tokens, queries, keys, values, self-attention, multi-head attention, position information, layer normalization, and residual blocks.
- Connect image features to tokens and reconstructed pixels. Restoration designs keep full spatial resolution instead of coarse patch tokens.
- Compare global attention with windowed attention: long-range interactions versus quadratic cost on large images.
- The Vision Transformer and Swin Transformer as general backbones; relative position bias.

**Lab.** Implement single-head self-attention on a 16 × 16 feature map, then count FLOPs for global attention versus 8 × 8 windows at 256 × 256.

**Read.** [Vaswani et al. (NeurIPS 2017)](https://arxiv.org/abs/1706.03762) · [Dosovitskiy et al. (ICLR 2021)](https://arxiv.org/abs/2010.11929) · [Liu et al. (ICCV 2021)](https://arxiv.org/abs/2103.14030)

### [32. IPT & SwinIR](../07-transformers/32-ipt-swinir/index.md)

**Q:** How did transformers enter low-level vision, and why did a compact windowed model win?

- Two routes: a huge pretrained general model (IPT) versus a compact windowed restoration backbone (SwinIR).

**Lab.** Draw how a token gains access to features across a previous window boundary, and trace the dimensions through a pretrained SwinIR model.

#### [32.1 IPT](../07-transformers/32-ipt-swinir/01-ipt.md)

**Q:** Does large-scale pretraining help low-level vision the way it helps language?

- Pretraining on corrupted ImageNet images for low-level image processing, then task adaptation.
- Multiple heads and tails around a shared transformer body: a general restoration backbone versus an SR output head.
- Contrastive learning for generalization, and the data and compute cost.

**Read.** [Chen et al. (CVPR 2021)](https://openaccess.thecvf.com/content/CVPR2021/html/Chen_Pre-Trained_Image_Processing_Transformer_CVPR_2021_paper.html)

#### [32.2 SwinIR](../07-transformers/32-ipt-swinir/02-swinir.md)

**Q:** How does a windowed transformer reconstruct pixels?

- Shallow convolutional features → residual Swin Transformer blocks → reconstruction head.
- Shifted windows, padding, and two places where convolution still matters.
- Classical, lightweight, and real-world variants, and Swin2SR as a follow-up.

**Read.** [Liang et al. (ICCVW 2021)](https://openaccess.thecvf.com/content/ICCV2021W/AIM/papers/Liang_SwinIR_Image_Restoration_Using_Swin_Transformer_ICCVW_2021_paper.pdf) · [Conde et al. (ECCVW 2022)](https://arxiv.org/abs/2209.11345)

### [33. HAT & interpretability](../07-transformers/33-hat-lam/index.md)

**Q:** How many input pixels does an SR network actually use, and can we make it use more?

- Attribution as a diagnostic: which LR pixels influenced one output patch.
- Design changes motivated by that diagnosis.

#### [33.1 Local attribution maps](../07-transformers/33-hat-lam/01-lam.md)

**Q:** Which input pixels does an SR network rely on for a given output patch?

- Path-integrated gradients adapted to SR, and the diffusion index as a measure of how widely a network looks.
- What LAM reveals about CNNs versus transformers.

**Read.** [Gu & Dong (CVPR 2021)](https://arxiv.org/abs/2011.11036)

#### [33.2 HAT](../07-transformers/33-hat-lam/02-hat.md)

**Q:** Why combine channel attention with window attention, and overlap the windows?

- Use HAT to explain combined channel and window attention.
- Overlapping cross-attention between neighboring windows.
- Same-task pretraining on ImageNet, HAT-L, and scaling.

**Read.** [Chen et al. (CVPR 2023)](https://openaccess.thecvf.com/content/CVPR2023/html/Chen_Activating_More_Pixels_in_Image_Super-Resolution_Transformer_CVPR_2023_paper.html)

### [34. The SR transformer family](../07-transformers/34-transformer-family/index.md)

**Q:** After SwinIR, what did transformer designs change, and what did each change buy?

- Design axes: window shape and size, mixing across windows, channel versus spatial attention, token dictionaries, and pretraining.
- Compare efficient variants through window size, token count, attention placement, tiling, memory, and runtime.

**Lab.** Compare EDSR, SwinIR, and HAT where pretrained models match the same degradation and scale. Inspect repeated structure, boundary artifacts, and end-to-end latency.

#### [34.1 Efficient transformers](../07-transformers/34-transformer-family/01-efficient.md)

**Q:** Can attention fit in a lightweight SR budget?

- ESRT: a lightweight CNN backbone plus an efficient transformer.
- ELAN: grouped multi-scale self-attention with shared attention maps.
- Omni-SR: omni self-attention across spatial and channel dimensions.

**Read.** [Lu et al. (CVPRW 2022)](https://arxiv.org/abs/2108.11084) · [Zhang et al. (ECCV 2022)](https://arxiv.org/abs/2203.06697) · [Wang et al. (CVPR 2023)](https://arxiv.org/abs/2304.10244)

#### [34.2 CAT, DAT & ART](../07-transformers/34-transformer-family/02-cat-dat-art.md)

**Q:** Can different window shapes and alternating spatial and channel attention widen the receptive field cheaply?

- Rectangle-window self-attention (CAT).
- Dual aggregation across spatial and channel dimensions (DAT).
- Dense and sparse attention modules (ART).

**Read.** [Chen et al. (NeurIPS 2022)](https://arxiv.org/abs/2211.13654) · [Chen et al. (ICCV 2023)](https://arxiv.org/abs/2308.03364) · [Zhang et al. (ICLR 2023)](https://arxiv.org/abs/2210.01427)

#### [34.3 SRFormer & GRL](../07-transformers/34-transformer-family/03-srformer-grl.md)

**Q:** How can windows grow larger, or hierarchies be modeled explicitly, without exploding cost?

- Permuted self-attention: trade channels for larger windows (SRFormer).
- Explicit modeling of global, regional, and local image hierarchies (GRL).

**Read.** [Zhou et al. (ICCV 2023)](https://arxiv.org/abs/2303.09735) · [Li et al. (CVPR 2023)](https://arxiv.org/abs/2303.00748)

#### [34.4 DRCT & ATD](../07-transformers/34-transformer-family/04-drct-atd.md)

**Q:** Can dense connections or a learned token dictionary push transformers further?

- DRCT: dense residual connections against the information bottleneck in deep Swin stacks.
- ATD: an adaptive token dictionary that gives each token context beyond its window.

**Read.** [Hsu et al. (CVPRW 2024)](https://arxiv.org/abs/2404.00722) · [Zhang et al. (CVPR 2024)](https://arxiv.org/abs/2401.08209)

### [35. State-space models](../07-transformers/35-state-space-models.md)

**Q:** Can a linear-time sequence model replace attention for restoration?

- State-space models in brief: from S4 to Mamba's selective scan with linear complexity.
- Use MambaIR and MambaIRv2 to introduce the scan order of spatial features and alternate ways to model long-range dependencies.
- The causality problem of 1D scans over 2D images, and MambaIRv2's attentive state space.
- Compare with windowed attention in accuracy, memory, and runtime.

**Read.** [Gu & Dao (COLM 2024)](https://arxiv.org/abs/2312.00752) · [Guo et al. (ECCV 2024)](https://arxiv.org/abs/2402.15648) · [Guo et al. (CVPR 2025)](https://openaccess.thecvf.com/content/CVPR2025/html/Guo_MambaIRv2_Attentive_State_Space_Restoration_CVPR_2025_paper.html)

## [Part VIII · Generative SR: flows and diffusion](../08-generative/index.md)

*How do we sample plausible detail, and keep it faithful to the input?*

### [36. SR as sampling: flows](../08-generative/36-flows-diverse-sr.md)

**Q:** Instead of one answer, can a model give us the whole distribution of plausible HR images?

- Use SRFlow to show another way to sample candidate HR images conditioned on one LR input. Compare with point estimates and diffusion sampling.
- Invertible networks, exact likelihood, and sampling temperature.
- Hierarchical conditional flows (HCFlow), and the NTIRE 2021 'Learning the super-resolution space' challenge: diversity versus consistency with the input.

**Read.** [Lugmayr et al. (ECCV 2020)](https://arxiv.org/abs/2006.14200) · [Liang et al. (ICCV 2021)](https://arxiv.org/abs/2108.05301)

### [37. Diffusion models from scratch](../08-generative/37-diffusion-basics.md)

**Q:** How can a model that only learns to remove a little noise generate a whole image?

- Forward noise addition and the learned denoising (reverse) process.
- The DDPM training objective (noise prediction) and its link to score matching.
- Sampling: ancestral DDPM sampling, deterministic DDIM, and why the number of steps matters.
- Conditioning: concatenation, cross-attention, classifier-free guidance, and ControlNet-style adapters.
- Latent diffusion in a VAE latent space, and flow matching and rectified flow in brief.

**Lab.** Train a tiny DDPM on 32 × 32 patches; visualize the forward process and samples at different step counts.

**Read.** [Ho et al. (NeurIPS 2020)](https://arxiv.org/abs/2006.11239) · [Song et al. (ICLR 2021)](https://arxiv.org/abs/2010.02502) · [Song et al. (ICLR 2021)](https://arxiv.org/abs/2011.13456) · [Rombach et al. (CVPR 2022)](https://arxiv.org/abs/2112.10752) · [Lipman et al. (ICLR 2023)](https://arxiv.org/abs/2210.02747)

### [38. Conditional diffusion SR](../08-generative/38-diffusion-sr/index.md)

**Q:** How do we condition a diffusion model on the LR image?

- Compare likelihood or posterior intuition, image-space versus latent-space processing, computation per step, total steps, and fidelity to the observed input.
- Explain why changing the seed can yield different plausible textures, and what that means for trust.

#### [38.1 SR3](../08-generative/38-diffusion-sr/01-sr3.md)

**Q:** Can repeated denoising, conditioned on the LR image, produce a sharp HR image?

- Introduce forward noise addition, the learned denoising process, and conditioning on the (upsampled) LR image.
- Follow SR3 from a noisy starting estimate through repeated denoising.
- Cascaded diffusion: SR models as the upsampling stages of image generators.

**Read.** [Saharia et al. (TPAMI 2022)](https://research.google/pubs/image-super-resolution-via-iterative-refinement/) · [Ho et al. (JMLR 2022)](https://arxiv.org/abs/2106.15282)

#### [38.2 SRDiff](../08-generative/38-diffusion-sr/02-srdiff.md)

**Q:** Does diffusing only the residual make diffusion SR easier?

- Predict the residual between the HR image and the upsampled LR image instead of the full image.
- An LR encoder to condition every denoising step.

**Read.** [Li et al. (Neurocomputing 2022)](https://arxiv.org/abs/2104.14951)

### [39. Training-free diffusion solvers](../08-generative/39-zero-shot-diffusion/index.md)

**Q:** Can an unconditional diffusion model solve SR without ever being trained for SR?

- Combine a pretrained unconditional prior with the known degradation operator $A$: posterior sampling without SR training.
- Connect back to the null space (Chapter 4) and to data consistency (Chapter 8).
- Strengths (any linear operator, no retraining) and weaknesses (known operator required, slow, sensitive to noise).

#### [39.1 ILVR](../08-generative/39-zero-shot-diffusion/01-ilvr.md)

**Q:** Can we steer each denoising step so that its low frequencies match the reference?

- Replace the low-pass content of each intermediate sample with that of the noised LR image.
- Controlling the strength via the scale of the low-pass filter.

**Read.** [Choi et al. (ICCV 2021)](https://arxiv.org/abs/2108.02938)

#### [39.2 DDRM & DDNM](../08-generative/39-zero-shot-diffusion/02-ddrm-ddnm.md)

**Q:** If the operator is linear, can we decompose it and generate only what it hides?

- DDRM: run diffusion in the SVD domain of the degradation operator.
- DDNM: range–null space decomposition. Keep the range-space part fixed by the LR image and let diffusion fill the null space.

**Read.** [Kawar et al. (NeurIPS 2022)](https://arxiv.org/abs/2201.11793) · [Wang et al. (ICLR 2023)](https://arxiv.org/abs/2212.00490)

#### [39.3 DPS](../08-generative/39-zero-shot-diffusion/03-dps.md)

**Q:** How do we handle noisy or nonlinear observations?

- Approximate the likelihood gradient through the denoised estimate.
- Robustness to measurement noise, and the cost of extra gradient computations.
- Generative diffusion priors for unknown degradations (GDP).

**Read.** [Chung et al. (ICLR 2023)](https://arxiv.org/abs/2209.14687) · [Fei et al. (CVPR 2023)](https://arxiv.org/abs/2304.01247)

### [40. Text-to-image priors](../08-generative/40-t2i-priors/index.md)

**Q:** Can a model trained on billions of images 'know' what the missing detail should look like?

- Adapting a pretrained latent diffusion model to restoration: ControlNet-style adapters, time-aware encoders, and feature wrapping.
- Semantic prompts: tags and captions as extra conditioning.
- Fidelity versus realism, color shifts, content consistency (CCSR), and data curation at scale (DreamClear).
- The Stable Diffusion ×4 upscaler as a baseline.

**Read.** [Sun et al. (arXiv 2023)](https://arxiv.org/abs/2401.00877) · [Ai et al. (NeurIPS 2024)](https://arxiv.org/abs/2410.18666)

#### [40.1 StableSR](../08-generative/40-t2i-priors/01-stablesr.md)

**Q:** How do you make Stable Diffusion respect an LR input without retraining it?

- Use StableSR to illustrate a pretrained diffusion prior adapted to restoration: a time-aware encoder injects LR features into a frozen model.
- Controllable feature wrapping to trade fidelity against realism.
- Progressive aggregation sampling for arbitrary-size images.

**Read.** [Wang, Yue, Zhou, Chan & Loy (IJCV 2024)](https://doi.org/10.1007/S11263-024-02168-7)

#### [40.2 DiffBIR](../08-generative/40-t2i-priors/02-diffbir.md)

**Q:** Should we clean the image first and generate detail second?

- Two stages: a restoration module removes degradations, then a diffusion module (IRControlNet) generates detail.
- Region-adaptive restoration guidance to balance quality and fidelity.

**Read.** [Lin et al. (ECCV 2024)](https://arxiv.org/abs/2308.15070)

#### [40.3 PASD & SeeSR](../08-generative/40-t2i-priors/03-semantic-guidance.md)

**Q:** Can recognizing what is in the image help restore it?

- Pixel-aware cross-attention and high-level information extraction (PASD).
- Degradation-aware prompt extraction with tag-style prompts (SeeSR).
- When semantic guidance helps, and when it invents the wrong content.

**Read.** [Yang et al. (ECCV 2024)](https://arxiv.org/abs/2308.14469) · [Wu et al. (CVPR 2024)](https://arxiv.org/abs/2311.16518)

#### [40.4 SUPIR](../08-generative/40-t2i-priors/04-supir.md)

**Q:** What happens when you scale the prior (SDXL), the data, and the captions?

- A large adaptor around SDXL, trained on large-scale curated data.
- Multimodal captions from a vision-language model as prompts; negative prompts for quality.
- Restoration-guided sampling to limit fidelity drift.

**Read.** [Yu et al. (CVPR 2024)](https://arxiv.org/abs/2401.13627)

### [41. Fewer steps](../08-generative/41-fast-diffusion/index.md)

**Q:** How do we keep diffusion's realism without paying for tens to hundreds of network evaluations?

- Why step count dominates cost: latency per step versus total steps.
- Shortening the chain (residual shifting), inversion, and distillation.
- Teacher–student distillation: progressive, consistency, adversarial, and score-based (variational and target score distillation).
- How speed, realism, and fidelity are evaluated together.

**Read.** [Song et al. (ICML 2023)](https://arxiv.org/abs/2303.01469) · [Sauer et al. (ECCV 2024)](https://arxiv.org/abs/2311.17042)

#### [41.1 ResShift](../08-generative/41-fast-diffusion/01-resshift.md)

**Q:** What if the chain started from the LR image instead of pure noise?

- Use ResShift to explain a shorter process shaped by the LR–HR residual (about 15 steps).
- A flexible noise schedule that trades fidelity against realism.

**Read.** [Yue, Wang & Loy (NeurIPS 2023)](https://proceedings.neurips.cc/paper_files/paper/2023/hash/2ac2eac5098dba08208807b65c5851cc-Abstract-Conference.html)

#### [41.2 SinSR](../08-generative/41-fast-diffusion/02-sinsr.md)

**Q:** Can a deterministic mapping distilled from ResShift do the job in one step?

- Derive a deterministic sampling path, then distill it into one step.
- A consistency-preserving loss that uses the ground truth.

**Read.** [Wang et al. (CVPR 2024)](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_SinSR_Diffusion-Based_Image_Super-Resolution_in_a_Single_Step_CVPR_2024_paper.html)

#### [41.3 OSEDiff](../08-generative/41-fast-diffusion/03-osediff.md)

**Q:** Can a pretrained Stable Diffusion start from the LR latent and finish in one step?

- Start from the LR image's latent instead of random noise.
- LoRA fine-tuning with variational score distillation as a regularizer.
- Speed and quality compared with multi-step methods.

**Read.** [Wu et al. (NeurIPS 2024)](https://papers.nips.cc/paper_files/paper/2024/hash/a8223b0ad64007423ffb308b0dd92298-Abstract-Conference.html)

#### [41.4 TSD-SR & other one-step models](../08-generative/41-fast-diffusion/04-one-step-family.md)

**Q:** Which distillation and control ideas made one-step real-world SR competitive?

- Compare few-step and one-step approaches, starting with target score distillation (TSD-SR).
- Adversarial diffusion distillation for SR (AddSR) and degradation-guided one-step SR (S3Diff).
- Diffusion inversion with an arbitrary number of steps (InvSR).
- Separately adjustable pixel-level and semantic-level strength with dual LoRA (PiSA-SR).

**Read.** [Dong et al. (CVPR 2025)](https://openaccess.thecvf.com/content/CVPR2025/html/Dong_TSD-SR_One-Step_Diffusion_with_Target_Score_Distillation_for_Real-World_Image_CVPR_2025_paper.html) · [Xie et al. (arXiv 2024)](https://arxiv.org/abs/2404.01717) · [Zhang et al. (arXiv 2024)](https://arxiv.org/abs/2409.17058) · [Yue et al. (CVPR 2025)](https://arxiv.org/abs/2412.09013) · [Sun et al. (CVPR 2025)](https://arxiv.org/abs/2412.03017)

### [42. Diffusion transformers & control](../08-generative/42-dit-controllable/index.md)

**Q:** What changes when the denoiser is a transformer, and how do we give users a fidelity dial?

- Diffusion transformers (DiT) and multimodal DiT priors as SR backbones.
- Introduce semantic conditioning, restoration strength, and data consistency as independent choices.
- Explain how to log generation settings and compare outputs under controlled conditions.

**Lab.** Generate alternatives with different seeds or strength settings. Compare tiny text and fine lines against the source and a paired reference where available.

**Read.** [Peebles & Xie (ICCV 2023)](https://arxiv.org/abs/2212.09748)

#### [42.1 DiT4SR](../08-generative/42-dit-controllable/01-dit4sr.md)

**Q:** How do we inject LR information into a multimodal diffusion transformer?

- Feeding LR tokens into the joint attention of a pretrained diffusion transformer.
- Cross-stream convolutions to strengthen local information.

**Read.** [Duan et al. (ICCV 2025)](https://arxiv.org/abs/2503.23580)

#### [42.2 ODTSR](../08-generative/42-dit-controllable/02-odtsr.md)

**Q:** Can one network, in one step, let the user dial between faithful and generative?

- End with ODTSR as a 2026 case study that combines a diffusion transformer, one-step inference, and adjustable noise conditioning for fidelity control.
- How the noise-level condition acts as a fidelity–realism knob.

**Read.** [Fang et al. (CVPR 2026)](https://openaccess.thecvf.com/content/CVPR2026/html/Fang_One-Step_Diffusion_Transformer_for_Controllable_Real-World_Image_Super-Resolution_CVPR_2026_paper.html)

### [43. Hallucination & uncertainty](../08-generative/43-hallucination-uncertainty.md)

**Q:** When a generative model adds detail, how do we know whether it is evidence or invention?

- Data-consistency checks: downsample the output and compare it with the input.
- Seed-variance maps as a cheap uncertainty estimate, and distribution-free uncertainty intervals.
- Hallucination scores and human studies for generative SR.
- Report generation settings (seed, steps, guidance, strength) so that results are reproducible.

**Lab.** Run a diffusion SR model with ten seeds; build a per-pixel variance map and compare it with the error map against the HR image.

**Read.** [Ren et al. (arXiv 2025)](https://arxiv.org/abs/2507.14367) · [Angelopoulos et al. (ICML 2022)](https://arxiv.org/abs/2202.05265)

## [Part IX · Arbitrary-scale, reference-based, and domain-specific SR](../09-specialized/index.md)

*What changes when the scale, the extra inputs, or the image domain change?*

### [44. Arbitrary-scale SR](../09-specialized/44-arbitrary-scale/index.md)

**Q:** How can one model upscale by ×1.5, ×3.2, or ×7 without retraining?

- Explain why a fixed ×2 or ×4 head operates on a predetermined output grid.
- Introduce scale-conditioned upsampling and querying a continuous coordinate-based representation at arbitrary output locations.
- Local features, relative coordinates, cell size, and the handling of unseen scales.

**Lab.** Query ×1.5, ×2, ×3.2, and ×4 from one model and compare with a fixed-scale method plus a resizing step.

#### [44.1 Meta-SR & ArbSR](../09-specialized/44-arbitrary-scale/01-meta-sr-arbsr.md)

**Q:** Can a small network predict the upsampling filter weights for any scale?

- The meta-upscale module: predict filter weights from the relative position and the scale.
- ArbSR: scale-aware convolutions and asymmetric (different horizontal and vertical) scales.

**Read.** [Hu et al. (CVPR 2019)](https://arxiv.org/abs/1903.00875) · [Wang et al. (ICCV 2021)](https://arxiv.org/abs/2004.03791)

#### [44.2 LIIF](../09-specialized/44-arbitrary-scale/02-liif.md)

**Q:** Can an image be stored as a function you can query at any coordinate?

- An encoder produces a feature map; an MLP decodes the RGB value at any continuous coordinate.
- Feature unfolding, local ensemble, and cell decoding.
- Generalization to scales far beyond training.

**Read.** [Chen, Liu & Wang (CVPR 2021)](https://openaccess.thecvf.com/content/CVPR2021/html/Chen_Learning_Continuous_Image_Representation_With_Local_Implicit_Image_Function_CVPR_2021_paper.html)

#### [44.3 After LIIF](../09-specialized/44-arbitrary-scale/03-after-liif.md)

**Q:** What did implicit representations need in order to recover high-frequency detail?

- Fourier-feature texture estimation (LTE) and attention-based local ensembles (CiaoSR).
- Neural operators (SRNO) and cascaded local implicit transformers (CLIT).
- Generative arbitrary-scale SR: normalizing flows (LINF) and implicit diffusion (IDM).

**Read.** [Lee & Jin (CVPR 2022)](https://arxiv.org/abs/2111.08918) · [Cao et al. (CVPR 2023)](https://arxiv.org/abs/2212.04362) · [Wei & Zhang (CVPR 2023)](https://arxiv.org/abs/2303.02584) · [Yao et al. (CVPR 2023)](https://arxiv.org/abs/2303.05156) · [Chen et al. (CVPR 2023)](https://arxiv.org/abs/2303.16513) · [Gao et al. (CVPR 2023)](https://arxiv.org/abs/2303.16491)

#### [44.4 Gaussian-splatting SR](../09-specialized/44-arbitrary-scale/04-gaussian-splatting.md)

**Q:** Can an image be represented as a set of 2D Gaussians and rendered at any resolution?

- Representing pixels or features as 2D Gaussians with learned shape and color.
- Rendering at arbitrary resolution, and comparison with implicit MLP decoders.

**Read.** [Hu et al. (arXiv 2024)](https://arxiv.org/abs/2407.18046) · [Chen et al. (ICCV 2025)](https://arxiv.org/abs/2501.06838)

### [45. Reference-based SR](../09-specialized/45-reference-based.md)

**Q:** If we have a related high-resolution photo, how do we borrow its detail safely?

- Compare a retrieved or supplied HR reference with internal examples.
- Explain correspondence, feature transfer, and the risk of copying incorrect detail.
- CrossNet (flow-based warping), SRNTT (neural texture transfer and the CUFED5 benchmark), TTSR (texture transformer), MASA-SR, C2-Matching, and DATSR.
- Practical settings: dual-camera phones (wide and telephoto), video key frames, and photo collections.

**Read.** [Zheng et al. (ECCV 2018)](https://arxiv.org/abs/1807.10547) · [Zhang et al. (CVPR 2019)](https://arxiv.org/abs/1903.00834) · [Yang et al. (CVPR 2020)](https://arxiv.org/abs/2006.04139) · [Jiang et al. (CVPR 2021)](https://arxiv.org/abs/2106.01863) · [Cao et al. (ECCV 2022)](https://arxiv.org/abs/2207.11938)

### [46. Faces](../09-specialized/46-faces.md)

**Q:** How do strong face priors restore detail, and how do they go wrong?

- Face hallucination: from class-specific priors to learned models.
- Geometric priors: landmarks and parsing maps (FSRNet).
- Generative priors (GPEN, GFPGAN) and codebook priors (VQFR, CodeFormer).
- Identity preservation (face-recognition similarity) versus realism, and fairness across demographic groups.

**Read.** [Liu, Shum & Freeman (IJCV 2007)](https://doi.org/10.1007/s11263-006-0029-5) · [Chen et al. (CVPR 2018)](https://arxiv.org/abs/1711.10703) · [Wang et al. (CVPR 2021)](https://arxiv.org/abs/2101.04061) · [Yang et al. (CVPR 2021)](https://arxiv.org/abs/2105.06070) · [Gu et al. (ECCV 2022)](https://arxiv.org/abs/2205.06803) · [Zhou et al. (NeurIPS 2022)](https://arxiv.org/abs/2206.11253)

### [47. Text & documents](../09-specialized/47-text-documents.md)

**Q:** When the goal is reading rather than looking, what should SR optimize?

- Scene-text SR with real LR–HR pairs (TextZoom, TSRN) and text-aware attention (TATT).
- Document scans: stroke width, binarization, and the resolution OCR needs.
- Connect SR to downstream OCR. For text, include character error rate (CER).
- The special danger of hallucinated characters: a plausible wrong digit is worse than a blurry one.

**Read.** [Wang et al. (ECCV 2020)](https://arxiv.org/abs/2005.03341) · [Ma et al. (CVPR 2022)](https://arxiv.org/abs/2203.09388)

### [48. Remote sensing](../09-specialized/48-remote-sensing.md)

**Q:** How does SR change when every pixel is a measurement of the Earth?

- Single-image and multi-temporal satellite SR (the PROBA-V challenge and HighRes-net), and the WorldStrat dataset.
- Pansharpening: fusing a high-resolution panchromatic band with lower-resolution multispectral bands.
- Hyperspectral SR and sensor-specific modulation transfer functions.
- Radiometric fidelity: for measurement, compare recovered values against a calibrated or otherwise independent reference.

**Read.** [Deudon et al. (arXiv 2020)](https://arxiv.org/abs/2002.06460) · [Cornebise et al. (NeurIPS 2022 Datasets & Benchmarks)](https://arxiv.org/abs/2207.06418) · [Masi, Cozzolino, Verdoliva & Scarpa (Remote Sensing 2016)](https://doi.org/10.3390/rs8070594)

### [49. Medical & scientific imaging](../09-specialized/49-medical-scientific.md)

**Q:** Where do fidelity requirements outweigh visual preference, and what does SR mean in a microscope?

- MRI and CT: 2D versus 3D SR, through-plane resolution, and self-supervised approaches (SMORE).
- Microscopy: content-aware restoration (CARE), and the distinction from optical super-resolution microscopy.
- Physical constraints, uncertainty estimates, and validation against independent references.
- Why invented detail is unacceptable in diagnosis, and what reviewers and regulators ask for.

**Read.** [Weigert et al. (Nature Methods 2018)](https://doi.org/10.1038/s41592-018-0216-7) · [Zhao et al. (IEEE TMI 2021)](https://doi.org/10.1109/TMI.2020.3037187)

### [50. Depth, thermal, stereo & more](../09-specialized/50-other-modalities.md)

**Q:** What new information, and what new constraints, come with other sensors and geometries?

- Guided depth SR using an aligned RGB image (deformable kernel networks).
- Thermal SR and the PBVS thermal challenges.
- Stereo SR with parallax attention (PASSRnet, NAFSSR).
- Light-field SR by spatial–angular disentangling (DistgSSR).
- Omnidirectional (360°) SR with distortion-aware transformers (OSRT).

**Read.** [Kim et al. (IJCV 2021)](https://arxiv.org/abs/1903.11286) · [Wang et al. (CVPR 2019)](https://arxiv.org/abs/1903.05784) · [Chu et al. (CVPRW 2022)](https://arxiv.org/abs/2204.08714) · [Wang et al. (TPAMI 2022)](https://arxiv.org/abs/2202.10603) · [Yu et al. (CVPR 2023)](https://arxiv.org/abs/2302.03453)

### [51. Task-driven SR](../09-specialized/51-task-driven.md)

**Q:** Does super-resolution actually help a downstream task, and if so, how should we train it?

- Connect SR to downstream OCR, detection, segmentation, or measurement.
- Is SR helpful for other vision tasks? Evidence from controlled studies.
- Task-driven losses that backpropagate a detector's loss into the SR network.
- When to skip pixels entirely and super-resolve features instead.

**Read.** [Dai et al. (WACV 2016)](https://arxiv.org/abs/1509.07009) · [Haris et al. (arXiv 2018)](https://arxiv.org/abs/1803.11316)

## [Part X · Burst, video, and deployment](../10-video-deployment/index.md)

*What changes with several frames, time, or a hardware budget?*

### [52. Burst & multi-frame SR](../10-video-deployment/52-burst/index.md)

**Q:** How do modern phones turn a handheld burst into one sharper photo?

- Return to the 1984 problem with modern learned alignment and feature fusion.
- Cover reference-frame selection, optical flow or deformable alignment, occlusion, confidence weighting, and sensor noise.
- Compare RGB bursts and RAW bursts. Introduce demosaicing, Bayer sampling, and the order of processing stages.

**Lab.** Compare the single best frame with registered fusion on the same synthetic sequence. Add motion and exposure changes, then inspect alignment failures and ghosting.

#### [52.1 Handheld multi-frame SR](../10-video-deployment/52-burst/01-handheld.md)

**Q:** How can natural hand tremor become a feature instead of a bug?

- Burst photography pipelines (HDR+) as background.
- Hand tremor as a source of subpixel shifts, and anisotropic kernel-regression merging directly from RAW.
- A robustness model for motion and occlusion.

**Read.** [Hasinoff et al. (ACM TOG 2016)](https://doi.org/10.1145/2980179.2980254) · [Wronski et al. (ACM TOG 2019)](https://arxiv.org/abs/1905.03277)

#### [52.2 Deep burst SR](../10-video-deployment/52-burst/02-deep-burst.md)

**Q:** Which parts of the classical burst pipeline should be learned?

- DBSR: learned flow-based alignment and attention-based fusion on RAW bursts.
- Deep reparametrization of the MAP objective, and end-to-end learning with Lucas–Kanade alignment.
- BIPNet and Burstormer: pseudo-burst features and transformer fusion.

**Read.** [Bhat, Danelljan, Van Gool & Timofte (CVPR 2021)](https://openaccess.thecvf.com/content/CVPR2021/html/Bhat_Deep_Burst_Super-Resolution_CVPR_2021_paper.html) · [Bhat et al. (ICCV 2021)](https://arxiv.org/abs/2108.08286) · [Lecouat et al. (ICCV 2021)](https://arxiv.org/abs/2104.06191) · [Dudhane et al. (CVPR 2022)](https://arxiv.org/abs/2110.03680) · [Dudhane et al. (CVPR 2023)](https://arxiv.org/abs/2304.01194)

### [53. Video SR](../10-video-deployment/53-video/index.md)

**Q:** How do we use neighboring frames without introducing flicker or ghosts?

- Explain alignment, propagation, recurrent or attention-based fusion, causality, and temporal coherence.
- Evaluate flicker, motion boundaries, scene cuts, latency, and streaming memory alongside per-frame quality.
- Datasets and temporal metrics: Vid4, REDS, Vimeo-90K, UDM10; tOF and tLPIPS.
- Space-time video SR as a combined task.

**Read.** [Liu et al. (Artificial Intelligence Review 2022)](https://arxiv.org/abs/2007.12928) · [Xiang et al. (CVPR 2020)](https://arxiv.org/abs/2002.11616)

#### [53.1 Sliding-window methods](../10-video-deployment/53-video/01-sliding-window.md)

**Q:** How do we align a few neighboring frames to the center frame?

- Explicit motion compensation with optical flow (VESPCN) and task-oriented flow (TOFlow).
- Deformable alignment in feature space (TDAN).
- Pyramid, cascading, and deformable alignment with temporal–spatial attention (EDVR, NTIRE 2019 winner).

**Read.** [Caballero et al. (CVPR 2017)](https://arxiv.org/abs/1611.05250) · [Xue et al. (IJCV 2019)](https://arxiv.org/abs/1711.09078) · [Tian et al. (CVPR 2020)](https://arxiv.org/abs/1812.02898) · [Wang et al. (CVPRW 2019)](https://arxiv.org/abs/1905.02716)

#### [53.2 Recurrent methods](../10-video-deployment/53-video/02-recurrent.md)

**Q:** Can information propagate across the whole video instead of a short window?

- Frame-recurrent propagation (FRVSR) and recurrent back-projection (RBPN).
- Use BasicVSR and BasicVSR++ to contrast independent frame processing with propagation across time: bidirectional propagation, flow-guided deformable alignment, and second-order grid propagation.

**Read.** [Sajjadi et al. (CVPR 2018)](https://arxiv.org/abs/1801.04590) · [Haris et al. (CVPR 2019)](https://arxiv.org/abs/1903.10128) · [Chan et al. (CVPR 2021)](https://arxiv.org/abs/2012.02181) · [Chan et al. (CVPR 2022)](https://openaccess.thecvf.com/content/CVPR2022/html/Chan_BasicVSR_Improving_Video_Super-Resolution_With_Enhanced_Propagation_and_Alignment_CVPR_2022_paper.html)

#### [53.3 Video transformers](../10-video-deployment/53-video/03-video-transformers.md)

**Q:** Can attention handle alignment and fusion jointly across many frames?

- Temporal mutual self-attention and parallel warping (VRT).
- A recurrent video restoration transformer with guided deformable attention (RVRT).

**Read.** [Liang et al. (IEEE TIP 2024)](https://arxiv.org/abs/2201.12288) · [Liang et al. (NeurIPS 2022)](https://arxiv.org/abs/2206.02146)

#### [53.4 Real-world & generative VSR](../10-video-deployment/53-video/04-real-world-vsr.md)

**Q:** How do we restore real, compressed videos and keep generated detail stable over time?

- Temporal coherence for GANs (TecoGAN) and the trade-offs of real-world VSR (RealBasicVSR).
- Diffusion-based VSR: Upscale-A-Video and motion-guided latent diffusion (MGLD-VSR).
- Text-to-video priors (STAR) and diffusion-transformer video restoration (SeedVR, SeedVR2).

**Read.** [Chu et al. (ACM TOG 2020)](https://arxiv.org/abs/1811.09393) · [Chan et al. (CVPR 2022)](https://arxiv.org/abs/2111.12704) · [Zhou et al. (CVPR 2024)](https://arxiv.org/abs/2312.06640) · [Yang et al. (ECCV 2024)](https://arxiv.org/abs/2312.00853) · [Xie et al. (ICCV 2025)](https://arxiv.org/abs/2501.02976) · [Wang et al. (CVPR 2025)](https://arxiv.org/abs/2501.01320) · [Wang et al. (ICLR 2026)](https://arxiv.org/abs/2506.05301)

### [54. Real-time upscaling](../10-video-deployment/54-real-time-upscaling.md)

**Q:** How do games render at 1080p and display at 4K with high frame rates?

- Spatial upscalers: edge-adaptive upsampling plus sharpening (AMD FSR 1).
- Temporal upscalers with jittered rendering and motion vectors (NVIDIA DLSS 2 and later, AMD FSR 2 and later, Intel XeSS, Apple MetalFX).
- Neural supersampling for real-time rendering.
- Upscaling versus frame generation; super-resolution inside video codecs (AV1) and video players.
- What differs from photo SR: hard latency budgets, temporal stability, and extra render-time inputs.

**Read.** [Xiao et al. (ACM TOG 2020)](https://doi.org/10.1145/3386569.3392376) · [AMD (GPUOpen)](https://gpuopen.com/fidelityfx-superresolution/) · [NVIDIA (nvidia.com)](https://www.nvidia.com/en-us/geforce/technologies/dlss/)

### [55. Deployment](../10-video-deployment/55-deployment.md)

**Q:** How do we ship an SR model that meets a latency and memory budget without losing quality?

- Translate the application into requirements for latency, memory, output resolution, fidelity, and allowable automation.
- Cover patch or tile inference with overlap and blending.
- Mixed precision, quantization (and why SR is sensitive to it), pruning, and distillation.
- Verify export and numerical parity with ONNX or a device-specific runtime (TensorRT, Core ML, TFLite, OpenVINO).
- Measure on the target device with disclosure of timing boundaries, warm-up, batch size, input resolution, and hardware. Compare seam behavior, memory use, and image quality before and after optimization.
- The ecosystem: OpenCV's dnn_superres module, spandrel, and OpenModelDB.

**Read.** [OpenCV (OpenCV docs)](https://docs.opencv.org/4.x/d9/de0/group__dnn__superres.html) · [chaiNNer (GitHub)](https://github.com/chaiNNer-org/spandrel)

## [Part XI · Synthesis](../11-synthesis/index.md)

*How do I put it all together, evaluate honestly, and keep learning?*

### [56. Capstone project](../11-synthesis/56-capstone.md)

**Q:** Can you compare four eras of SR honestly, on the same images, with one protocol?

- Compare bicubic, a trained SRCNN or EDSR-style CNN, a pretrained transformer such as SwinIR, and a blind real-world model such as Real-ESRGAN. Add one pretrained diffusion model for the advanced version.
- Use two evaluation tracks. For controlled synthetic ×4 images, report paired fidelity with one common protocol and compare models whose training assumptions match the track. For real degraded images, inspect crops, collect suitable perceptual or human assessments, and use paired scores only where aligned references exist.
- Produce a results table, linked-zoom comparisons, a runtime and memory table, and three explained failure cases. Publish configuration, dataset provenance, seeds, checkpoints, and execution steps.
- Write the final discussion around three questions. Where did each method improve reconstruction? Which details had independent evidence? What did each improvement cost in time and memory?

### [57. Trust & ethics](../11-synthesis/57-trust-ethics.md)

**Q:** When is an upscaled image evidence, and when is it an illustration?

- An SR output is an estimate, not a measurement: what can and cannot be claimed from it.
- Forensics and courts: AI-enhanced footage has been excluded as evidence (for example, a 2024 ruling in Washington State).
- Medical and scientific risk: invented structure in diagnosis or measurement.
- Bias: what PULSE's 2020 outputs showed about dataset and prior bias.
- Disclosure and provenance: labeling enhanced images, and content credentials (C2PA).

**Read.** [C2PA (c2pa.org)](https://c2pa.org/)

### [58. Open problems](../11-synthesis/58-open-problems.md)

**Q:** What is still unsolved, and where could you contribute?

- Explore performance under unseen degradations, calibration of uncertainty, controlling invented detail, faithful recovery at large scales, temporal consistency, and efficiency on limited hardware.
- Evaluation that agrees with human judgment, and benchmarks that measure hallucination.
- All-in-one restoration and foundation models for low-level vision.

**Read.** [Moser et al. (IEEE TNNLS 2025)](https://arxiv.org/abs/2401.00736) · [Li et al. (IJCV 2025)](https://arxiv.org/abs/2308.09388)

### [59. How to read SR papers](../11-synthesis/59-reading-papers.md)

**Q:** How do you extract what matters from a new SR paper in an hour?

- Extract the task definition, observation model, prior or architecture, training data, inference cost, evaluation protocol, ablations, failure cases, and reproducibility details from every paper.
- Read results tables critically: same degradation, same test sets, self-ensemble or not, Y or RGB, and parameters counted at which resolution?
- Trace one idea across eras. Compare classical back-projection with a learned back-projection network, internal patch recurrence with ZSSR, and channel attention with spatial self-attention.
- Where to find papers and code: CVF Open Access, arXiv, NTIRE challenge reports, and curated lists.

**Lab.** Use a one-page paper-notes template for the next three papers you read.

**Read.** [NTIRE (CVPR 2026)](https://cvlai.net/ntire/2026/) · [Wang (GitHub)](https://github.com/ChaofWang/Awesome-Super-Resolution)

## [Appendices and reference pages](../appendix/index.md)

### [Math refresher](../appendix/math-refresher.md)

**Q:** Which mathematical tools do these notes rely on?

- Discrete convolution and correlation.
- Fourier transforms, sampling, and aliasing.
- Linear algebra: least squares, the SVD, range and null spaces, and adjoints.
- Probability: Bayes' rule, likelihood, priors, MAP and MMSE estimation.
- Gradients, the chain rule, and loss functions.
- Attention notation, and the SDE/ODE view of diffusion.

### [Notation](../appendix/notation.md)

**Q:** Which symbols mean what, everywhere in these notes?

### [Glossary](../appendix/glossary.md)

**Q:** What does this term mean?

### [Architecture atlas](../appendix/architecture-atlas.md)

**Q:** How do the methods compare at a glance?

- For each method, record its key idea, task, training regime, scale support, main cost, and paper link.

### [Benchmark recipes](../appendix/benchmark-recipes.md)

**Q:** How exactly were the numbers in these notes produced?

- Publish generation scripts, metrics and rounding conventions, split definitions, qualitative sample lists, and hardware details.
- MATLAB-compatible bicubic in Python, Y-channel conversion, border shave, and FLOP counting conventions.

### [Troubleshooting](../appendix/troubleshooting.md)

**Q:** My SR results look wrong. Where do I start?

- Diagnose mismatched image dimensions, range or color errors, metrics below bicubic, half-pixel shifts, seams, ringing, excessive texture, color shifts in diffusion outputs, ghosting, and flicker.

### [Exercise solutions](../appendix/exercise-solutions.md)

**Q:** How do I check my answers to the labs and quick checks?

- Worked solutions for bilinear interpolation, complementary subpixel samples, PSNR, PixelShuffle shapes, null-space construction, and benchmark interpretation.

## Running lesson

At every stage, ask where the proposed HR detail comes from. It may come from nearby observed pixels, multiple shifted measurements, repeated patterns, training examples, a reference image, or a learned generative prior.
