# Image Super-Resolution

## Beginner-to-advanced web notes outline

**Starting question.** Given a small, blurry photograph, how can we produce a larger image whose details are as faithful as the available evidence allows?

**Recommended scope.** Follow single-image super-resolution from basic resizing through classical and learned methods. Introduce multi-frame reconstruction early to explain the history, then return to burst and video methods once the single-image concepts are in place. Keep the historical timeline separate from the order in which you teach the concepts.

## Contents

| Part | Chapters | Main question |
| --- | --- | --- |
| [Start here](#start-here) | 0 | What should a super-resolution system do? |
| [Image formation](#part-i--image-formation-and-the-inverse-problem) | 1–4 | What information does a low-resolution image retain? |
| [Traditional methods](#part-ii--traditional-and-pre-deep-learning-methods) | 5–9 | How did researchers use interpolation, multiple frames, and patches? |
| [Deep learning foundations](#part-iii--deep-learning-foundations) | 10–12 | How does a network learn to reconstruct a larger image? |
| [CNN architectures](#part-iv--cnn-architectures-for-super-resolution) | 13–16 | Why did later CNNs use new upsampling and feature extraction designs? |
| [Evaluation](#part-v--datasets-metrics-and-reproducible-evaluation) | 17–19 | How do we compare methods fairly? |
| [Perceptual and real-world SR](#part-vi--perceptual-and-real-world-super-resolution) | 20–23 | How do we handle natural-looking detail and unknown degradations? |
| [Transformers](#part-vii--transformers-for-super-resolution) | 24–26 | What does attention contribute to reconstruction? |
| [Diffusion and advanced models](#part-viii--diffusion-and-advanced-single-image-methods) | 27–31 | How do generative and continuous models expand the task? |
| [Extensions and deployment](#part-ix--multi-image-extensions-deployment-and-capstone) | 32–36 | What changes with several frames, specialized images, or a hardware budget? |

## Start here

### 0. Write the problem statement

- **Input.** One or more low-resolution (LR) images. State the scale factor, the assumed degradation, and whether the inputs are aligned.
- **Output.** A high-resolution (HR) estimate on a specified pixel grid. For example, ×4 converts a 128 × 96 image into a 512 × 384 image, with four times the width and height and sixteen times the pixel count.
- **Objective.** Estimate edges, structures, and textures while preserving evidence in the input. Decide whether the application values fidelity, visual realism, downstream task performance, or a balance.
- **Core ambiguity.** Under 2 × 2 averaging, a flat patch with all values equal to 100 and a checkerboard alternating between 0 and 200 both become a single pixel of value 100. The same LR pixel is compatible with different HR scenes.
- **Three recurring inputs.** Use one clean ×4 synthetic pair, one LR image with blur, noise, and JPEG compression, and one set of slightly shifted LR frames. Reuse the same crops across chapters.
- **Opening visual.** Show the LR input, bicubic output, and known HR target with linked zoom. Include a flat area, a diagonal edge, and a fine repeating pattern.

## Part I — Image formation and the inverse problem

### 1. Images as sampled signals

- Pixels, channels, tensors, image dimensions, resolution versus sharpness, and spatial versus intensity resolution.
- Grayscale, RGB, luminance and chroma, pixel ranges, bit depth, and why resizing in linear light can differ from resizing gamma-encoded values.
- Read a pixel grid and trace the dimensions of an image from input through output.

### 2. Sampling, aliasing, and optical blur

- Continuous scenes, spatial frequency, the Nyquist idea, antialiasing filters, and signal bandwidth.
- Show how stripes produce moiré under decimation and how low-pass filtering changes that result.
- Introduce the point spread function (PSF), blur kernels, defocus, motion blur, and sensor sampling. Use a 1D example before the 2D frequency-domain explanation.

### 3. The forward degradation model

- Write a simplified single-image model as $y = (x \ast k)\downarrow_s + n$, with HR image $x$, kernel $k$, downsampling factor $s$, and noise $n$. Add compression as a separate operator when needed.
- Extend it to multiple views as $y_i = D_i B_i W_i x + n_i$, with warp $W_i$, blur $B_i$, and sampling $D_i$. Explain what changes for RAW versus processed RGB.
- Compare a known bicubic degradation, a known blur-plus-downsampling pipeline, and an unknown real camera or Internet pipeline.
- Lab. Build selectable blur, downsampling, noise, and JPEG stages and inspect how their ordering changes the LR image.

### 4. The inverse problem and the task taxonomy

- Explain underdetermination, identifiability, reconstruction error, data consistency, and an image prior. Treat the degradation operator and prior as separate modeling choices.
- Define single-image SR (SISR), multi-image or burst SR, and video SR. Distinguish reference-based SR as a separate setting with an extra exemplar.
- Cover known-degradation or non-blind SR, blind SR, real-world SR, fixed integer scale, and arbitrary scale.
- Set expectations for ambiguity. Downsampling agreement is a useful check, and distinct HR candidates can still satisfy it.

## Part II — Traditional and pre-deep-learning methods

### 5. Interpolation as the first baseline

- Walk through nearest-neighbor, bilinear, bicubic, and Lanczos interpolation. Use a 1D between-sample example and then compare 2D edge crops.
- Explain kernel support, separability, coordinate conventions, and boundary handling.
- Examine blockiness, smoothing, and ringing. Introduce edge-directed interpolation and optional wavelet or frequency-domain sharpening as classical single-image variants.
- Lab. Compute one bilinear pixel by hand and produce four method outputs from the same LR input.

### 6. The first historical branch — multi-frame reconstruction

- Start with the often-cited 1984 work of Tsai and Huang on multiframe reconstruction using the Fourier domain.
- Explain subpixel shifts and complementary samples. Show that identical frames help average independent noise, while suitably shifted observations may add spatial information.
- Follow registration → mapping to a common grid → fusion → reconstruction. Introduce aliasing relationships, registration accuracy, and the assumptions behind frequency-domain reconstruction.
- Lab. Generate complementary samples from a small HR grid, recover the grid from several shifted frames, then repeat with an alignment error.
- Read [Tsai and Huang’s bibliographic record](https://cir.nii.ac.jp/crid/1570291226289224960?lang=en) and [Park et al.’s classical overview](https://ieeexplore.ieee.org/document/1203207).

### 7. Spatial-domain reconstruction and image priors

- Explain iterative back-projection (IBP) through a repeatable loop. Degrade the current estimate, compare it with the observations, and back-project the residual.
- Cover projection onto convex sets (POCS), regularized least squares, maximum a posteriori (MAP) estimation, and robust data terms as representative approaches.
- Derive the shared optimization view $\hat{x}=\arg\min_x \left[\lVert Ax-y\rVert^2+\lambda R(x)\right]$. Compare smoothness, edge-preserving total variation (TV), and robust priors. Introduce the role of the regularization weight.
- Read [Irani and Peleg on image registration and SR (1991)](https://www.cse.unr.edu/~bebis/CS791E/FinalPresPapers/ResolutionIrani.pdf) and [Farsiu et al. on robust multiframe SR (2004)](https://pubmed.ncbi.nlm.nih.gov/15462143/).

### 8. Example-based single-image super-resolution

- Define an image patch and an LR–HR patch pair. Explain patch matching, transferring candidate HR detail, overlapping patches, and combining their estimates.
- Compare external examples from a training set with internal recurrence of patterns across positions and scales in the input image.
- Show when patch recurrence can help with repeated textures and when unfamiliar structures create poor matches.
- Read [Freeman et al. (2002)](https://vision.csee.wvu.edu/classes/cs674-f17/reading/Example-basedSuperResolution_IEEECGA2002.pdf) and [Glasner et al. (2009)](https://pages.cs.wisc.edu/~dyer/cs534/papers/super-resolution2009.pdf).

### 9. Sparse coding and local regression

- Cover coupled LR/HR dictionaries, sparse coefficients, neighbor embedding, and learned interpolation weights.
- Follow anchored neighborhood regression (ANR) and A+ as faster ways to map patches using precomputed local regressors.
- Compare four possible sources of information or assumptions before introducing deep learning. These are extra observations, handcrafted priors, external examples, and internal recurrence.
- Read [Yang et al. on sparse representation (2010)](https://pubmed.ncbi.nlm.nih.gov/20483687/) and [Timofte et al. on ANR (2013)](https://openaccess.thecvf.com/content_iccv_2013/html/Timofte_Anchored_Neighborhood_Regression_2013_ICCV_paper.html).

## Part III — Deep learning foundations

### 10. Learn the CNN concepts that SR uses

- Convolution as a learned spatial filter, feature maps, channels, activation functions, stride, padding, and receptive field.
- Parameter counts, the difference between theoretical and effective receptive field, and skip connections.
- Trace the tensor shapes of a small SR network on a single image patch.

### 11. Train and validate an SR model

- Create aligned LR/HR training pairs, extract paired crops, apply paired augmentation, and split by image or scene before patch extraction.
- Explain forward pass, backpropagation, optimizer, learning rate, checkpoint, validation, and inference.
- Start with L1, L2, and Charbonnier loss. Explain how the objective influences averaged detail, smoothness, and convergence. Reserve feature and adversarial losses for Part VI.
- Lab. Overfit one small batch as a pipeline check, then train on many images and evaluate on held-out scenes.

### 12. Where upsampling happens

- Compare pre-upsampling, late upsampling, progressive upsampling, and iterative up/down projection.
- Explain resize-and-convolve, transposed convolution, learned subpixel convolution (PixelShuffle), and a skip from an upsampled LR input.
- Draw the PixelShuffle transformation from $Cr^2 \times H \times W$ to $C \times rH \times rW$. Inspect checkerboard or periodic artifacts and boundary effects.

## Part IV — CNN architectures for super-resolution

### 13. SRCNN — the bridge from patches to end-to-end learning

- Follow bicubic enlargement, patch-feature extraction, nonlinear feature mapping, and HR reconstruction.
- Connect each stage to the earlier example-based pipeline. Explain the cost of carrying out learned convolutions on the enlarged grid.
- Lab. Train a small SRCNN and compare it against bicubic using the same input and metric implementation.
- Read [the 2014 conference paper record](https://mlanthology.org/eccv/2014/dong2014eccv-learning/) and [the 2016 journal article](https://pubmed.ncbi.nlm.nih.gov/26761735/).

### 14. Deeper and faster CNNs

- **VDSR.** Deeper features and image residual learning.
- **FSRCNN.** Feature extraction and mapping in LR space followed by learned transposed convolution.
- **ESPCN.** LR-space computation followed by subpixel upsampling.
- Compare depth, parameter counts, computation on LR versus HR grids, and output artifacts. Read [VDSR](https://openaccess.thecvf.com/content_cvpr_2016/html/Kim_Accurate_Image_Super-Resolution_CVPR_2016_paper.html), [FSRCNN](https://arxiv.org/abs/1608.00367), and [ESPCN](https://openaccess.thecvf.com/content_cvpr_2016/papers/Shi_Real-Time_Single_Image_CVPR_2016_paper.pdf).

### 15. Residual, dense, and channel-attention families

- **SRResNet and EDSR/MDSR.** Residual backbones, residual scaling, batch normalization choices, and multiscale design.
- **RDN and RCAN.** Dense feature reuse, residual-in-residual structure, and channel reweighting. Compare channel attention with the spatial token interactions introduced later.
- **Lab.** Train an EDSR-style baseline, then measure the effect of adding or removing one architectural component.
- Read [SRResNet in the SRGAN paper](https://openaccess.thecvf.com/content_cvpr_2017/html/Ledig_Photo-Realistic_Single_Image_CVPR_2017_paper.html), [EDSR](https://openaccess.thecvf.com/content_cvpr_2017_workshops/w12/html/Lim_Enhanced_Deep_Residual_CVPR_2017_paper.html), [RDN](https://openaccess.thecvf.com/content_cvpr_2018/html/Zhang_Residual_Dense_Network_CVPR_2018_paper.html), and [RCAN](https://www.ecva.net/papers/eccv_2018/papers_ECCV/html/Yulun_Zhang_Image_Super-Resolution_Using_ECCV_2018_paper.php).

### 16. Progressive, feedback, and lightweight CNNs

- Use LapSRN to illustrate progressive scaling, DBPN to illustrate learned back-projection and iterative up/down feature refinement, and CARN or IMDN to illustrate lighter feature aggregation.
- Introduce recursive or shared blocks, feature distillation, multi-scale heads, and practical comparisons of speed versus fidelity.
- Ask readers to match a failure or resource limitation with the architectural choice designed to address it.

## Part V — Datasets, metrics, and reproducible evaluation

### 17. Build a dataset and choose benchmarks

- Explain training, validation, and test splits. Cover DIV2K and Flickr2K for training, and Set5, Set14, BSD100, Urban100, and Manga109 as common evaluation collections.
- Compare synthetic paired data, carefully captured and aligned real pairs such as RealSR, and unpaired real photos.
- Document split provenance, resize implementation, scale, seed, preprocessing, image alignment, and licensing before publishing benchmark examples.
- Read [NTIRE 2017](https://openaccess.thecvf.com/content_cvpr_2017_workshops/w12/html/Timofte_NTIRE_2017_Challenge_CVPR_2017_paper.html) and [the RealSR benchmark paper](https://openaccess.thecvf.com/content_ICCV_2019/papers/Cai_Toward_Real-World_Single_Image_Super-Resolution_A_New_Benchmark_and_a_ICCV_2019_paper.pdf).

### 18. Measure fidelity, perceptual quality, and cost

- **Paired fidelity.** Explain MAE, MSE, PSNR, and SSIM. Work through PSNR for one tiny example and show how pixel range changes the formula.
- **Perceptual comparison.** Introduce LPIPS or DISTS for paired feature-space comparison. Discuss distribution-level metrics such as FID and why an aggregate score has limited meaning on a tiny set.
- **Unpaired assessment.** Compare cautious use of no-reference metrics such as NIQE with user preference studies, source consistency checks, and inspected crops.
- **Efficiency.** Report parameters, MACs or FLOPs with the counting convention, inference latency, peak memory, input/output sizes, hardware, and precision. Distinguish measured speed from theoretical work.

### 19. Set a reproducible comparison protocol

- Fix degradation, test splits, scale, image range, cropping or border shave, and RGB or Y-channel evaluation. Record the exact color conversion and whether PSNR is averaged across images or derived from pooled errors.
- Inspect smooth regions, text, line patterns, faces, and repetitive textures at matching zoom. Record ringing, oversharpening, texture hallucination, and tiling seams.
- Report fidelity and perceptual measures together when both matter. Include data consistency checks, failure cases, training budget, and controlled ablations.
- Lab. Run bicubic, SRCNN, and a stronger CNN under one metric script and explain how changing just the protocol changes the reported score.
- Read [Wang et al.’s deep SR survey](https://pubmed.ncbi.nlm.nih.gov/32217470/) and [Blau and Michaeli on perception and distortion](https://openaccess.thecvf.com/content_cvpr_2018/html/Blau_The_Perception-Distortion_Tradeoff_CVPR_2018_paper.html).

## Part VI — Perceptual and real-world super-resolution

### 20. From pixel fidelity to perceptual quality

- Explain why averaging several plausible details can look smooth. Introduce feature-space loss and the perception–distortion trade-off.
- Explain the generator and discriminator in SRGAN, then ESRGAN’s architectural and training changes.
- Lab. Compare a fidelity-oriented CNN and a GAN-based model on the same brick, hair, and printed-text crops. Mark details corresponding to the reference and plausible additions.
- Read [SRGAN](https://openaccess.thecvf.com/content_cvpr_2017/html/Ledig_Photo-Realistic_Single_Image_CVPR_2017_paper.html) and [ESRGAN](https://openaccess.thecvf.com/content_eccv_2018_workshops/w25/html/Wang_ESRGAN_Enhanced_Super-Resolution_Generative_Adversarial_Networks_ECCVW_2018_paper.html).

### 21. Blind SR and test-time internal learning

- Contrast supplying an estimated kernel or degradation condition to a network with training over many degradations and adapting to each test image.
- Use ZSSR to revisit internal patch recurrence. Use KernelGAN for test-image kernel estimation and an iterative kernel or degradation estimator as an optional follow-up.
- Lab. Degrade a test image with unseen blur, then compare a bicubic-trained model, a degradation-conditioned model, and a self-adapting approach where feasible.
- Read [ZSSR](https://openaccess.thecvf.com/content_cvpr_2018/html/Shocher_Zero-Shot_Super-Resolution_Using_CVPR_2018_paper.html).

### 22. Model real degradations

- Cover blur families, resize kernels, sensor and processed-image noise, JPEG compression, repeated resizing, ringing, and nonlinear camera processing.
- Compare BSRGAN’s degradation randomization and Real-ESRGAN’s high-order synthetic training pipeline. Explain why the training degradation distribution affects performance on real images.
- Design a simple synthetic degradation generator, then compare its outputs with sampled real degraded images. Include ×2, ×4, and compound failure examples.
- Read [BSRGAN](https://openaccess.thecvf.com/content/ICCV2021/papers/Zhang_Designing_a_Practical_Degradation_Model_for_Deep_Blind_Image_Super-Resolution_ICCV_2021_paper.pdf) and [Real-ESRGAN](https://openaccess.thecvf.com/content/ICCV2021W/AIM/papers/Wang_Real-ESRGAN_Training_Real-World_Blind_Super-Resolution_With_Pure_Synthetic_Data_ICCVW_2021_paper.pdf).

### 23. Other formulations for real images

- Compare paired real-image supervision, synthetic-to-real generalization, unpaired or weakly supervised learning, and test-time adaptation.
- Introduce learned degradation priors, plug-and-play priors, and deep unfolding as ways to connect physical observation models with learned modules.
- Discuss uncertainty and record visually persuasive changes when the image is used to support a decision about the underlying scene.

## Part VII — Transformers for super-resolution

### 24. Attention from image patches up

- Teach tokens, queries, keys, values, self-attention, multi-head attention, position information, layer normalization, and residual blocks.
- Connect image features to tokens and reconstructed pixels. Explain how restoration designs preserve spatial detail.
- Compare global attention with windowed attention. Walk through the trade-off between long-range interactions and the cost of processing large images.

### 25. From IPT to SwinIR

- **IPT.** Pretraining for low-level image processing, task adaptation, and the distinction between a general restoration backbone and an SR output head.
- **SwinIR.** Shallow convolutional features → residual Swin Transformer blocks → reconstruction head. Explain shifted windows, padding, and two places where convolution still matters.
- Lab. Draw how a token gains access to features across a previous window boundary and trace the dimensions through a pretrained SwinIR model.
- Read [IPT](https://openaccess.thecvf.com/content/CVPR2021/html/Chen_Pre-Trained_Image_Processing_Transformer_CVPR_2021_paper.html) and [SwinIR](https://openaccess.thecvf.com/content/ICCV2021W/AIM/papers/Liang_SwinIR_Image_Restoration_Using_Swin_Transformer_ICCVW_2021_paper.pdf).

### 26. HAT, hybrids, and efficient transformer design

- Use HAT to explain combined channel and window attention and overlapping cross-window interactions.
- Compare efficient variants through window size, token count, attention placement, tiling, memory, and runtime.
- Lab. Compare EDSR, SwinIR, and HAT where pretrained models match the same degradation and scale. Inspect repeated structure, boundary artifacts, and end-to-end latency.
- Read [HAT](https://openaccess.thecvf.com/content/CVPR2023/html/Chen_Activating_More_Pixels_in_Image_Super-Resolution_Transformer_CVPR_2023_paper.html).

## Part VIII — Diffusion and advanced single-image methods

### 27. Learn diffusion with SR3

- Introduce forward noise addition, the learned denoising process, and conditioning on the LR image.
- Follow SR3 from a noisy starting estimate through repeated denoising. Explain why changing the seed can yield different plausible textures.
- Compare likelihood or posterior intuition, image-space versus latent-space processing, computation per step, total steps, and fidelity to the observed input.
- Read [SR3](https://research.google/pubs/image-super-resolution-via-iterative-refinement/).

### 28. Pretrained priors, faster diffusion, and controllable outputs

- Use StableSR to illustrate a pretrained diffusion prior adapted to restoration and ResShift to explain a shorter process shaped by the LR–HR residual.
- Compare few-step and one-step approaches through SinSR, OSEDiff, and TSD-SR. Introduce teacher–student distillation and discuss how speed, realism, and fidelity are evaluated.
- End with ODTSR as a 2026 case study that combines a diffusion transformer, one-step inference, and adjustable noise conditioning for fidelity control.
- Lab. Generate alternatives with different seeds or strength settings. Compare tiny text and fine lines against the source and a paired reference where available.
- Read [StableSR](https://doi.org/10.1007/S11263-024-02168-7), [ResShift](https://proceedings.neurips.cc/paper_files/paper/2023/hash/2ac2eac5098dba08208807b65c5851cc-Abstract-Conference.html), [SinSR](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_SinSR_Diffusion-Based_Image_Super-Resolution_in_a_Single_Step_CVPR_2024_paper.html), [OSEDiff](https://papers.nips.cc/paper_files/paper/2024/hash/a8223b0ad64007423ffb308b0dd92298-Abstract-Conference.html), [TSD-SR](https://openaccess.thecvf.com/content/CVPR2025/html/Dong_TSD-SR_One-Step_Diffusion_with_Target_Score_Distillation_for_Real-World_Image_CVPR_2025_paper.html), and [ODTSR](https://openaccess.thecvf.com/content/CVPR2026/html/Fang_One-Step_Diffusion_Transformer_for_Controllable_Real-World_Image_Super-Resolution_CVPR_2026_paper.html).

### 29. Continuous and arbitrary-scale SR

- Explain why a fixed ×2 or ×4 head operates on a predetermined output grid. Introduce scale-conditioned upsampling and querying a continuous coordinate-based representation at arbitrary output locations.
- Use Meta-SR and LIIF to compare two approaches. Introduce local features, relative coordinates, cell size, and the handling of unseen scales.
- Lab. Query ×1.5, ×2, ×3.2, and ×4 from one model and compare with a fixed-scale method plus a resizing step.
- Read [LIIF](https://openaccess.thecvf.com/content/CVPR2021/html/Chen_Learning_Continuous_Image_Representation_With_Local_Implicit_Image_Function_CVPR_2021_paper.html).

### 30. Other backbones and output distributions

- **State-space models.** Use MambaIR and MambaIRv2 to introduce the scan order of spatial features and alternate ways to model long-range dependencies.
- **Normalizing flows.** Use SRFlow to show another way to sample candidate HR images conditioned on one LR input. Compare with point estimates and diffusion sampling.
- **Generative controls.** Introduce semantic conditioning, restoration strength, and data consistency as independent choices. Explain how to log generation settings and compare outputs under controlled conditions.
- Read [MambaIRv2](https://openaccess.thecvf.com/content/CVPR2025/html/Guo_MambaIRv2_Attentive_State_Space_Restoration_CVPR_2025_paper.html).

### 31. Reference-based, domain-specific, and task-aware SR

- Compare a retrieved or supplied HR reference with internal examples. Explain correspondence, feature transfer, and the risk of copying incorrect detail.
- Survey text and documents, faces, microscopy, medical imaging, satellite imagery, and thermal or depth inputs. Identify what observable information and evaluation criterion each task needs.
- Connect SR to downstream OCR, detection, segmentation, or measurement. For text, include character error rate. For measurement, compare recovered values against a calibrated or otherwise independent reference.
- Discuss cross-domain generalization, physical constraints, uncertainty estimates, and where fidelity requirements outweigh visual preference.

## Part IX — Multi-image extensions, deployment, and capstone

### 32. Burst and multi-frame image SR

- Return to the 1984 problem with modern learned alignment and feature fusion. Cover reference-frame selection, optical flow or deformable alignment, occlusion, confidence weighting, and sensor noise.
- Compare RGB bursts and RAW bursts. Introduce demosaicing, Bayer sampling, and the order of processing stages.
- Lab. Compare the single best frame with registered fusion on the same synthetic sequence. Add motion and exposure changes, then inspect alignment failures and ghosting.
- Read [Deep Burst Super-Resolution](https://openaccess.thecvf.com/content/CVPR2021/html/Bhat_Deep_Burst_Super-Resolution_CVPR_2021_paper.html).

### 33. Video super-resolution

- Explain alignment, propagation, recurrent or attention-based fusion, causality, and temporal coherence.
- Use BasicVSR and BasicVSR++ to contrast independent frame processing with propagation across time.
- Evaluate flicker, motion boundaries, scene cuts, latency, and streaming memory alongside per-frame quality.
- Read [BasicVSR++](https://openaccess.thecvf.com/content/CVPR2022/html/Chan_BasicVSR_Improving_Video_Super-Resolution_With_Enhanced_Propagation_and_Alignment_CVPR_2022_paper.html).

### 34. Deployment and efficient inference

- Translate the application into requirements for latency, memory, output resolution, fidelity, and allowable automation.
- Cover patch or tile inference with overlap and blending, mixed precision, quantization, pruning, and distillation. Verify export and numerical parity with an ONNX or device-specific runtime if deployment is in scope.
- Measure on the target device with disclosure of timing boundaries, warm-up, batch size, input resolution, and hardware. Compare seam behavior, memory use, and image quality before and after optimization.

### 35. Reproducible capstone

- Compare bicubic, a trained SRCNN or EDSR-style CNN, a pretrained transformer such as SwinIR, and a blind real-world model such as Real-ESRGAN. Add one pretrained diffusion model for the advanced version.
- Use two evaluation tracks. For controlled synthetic ×4 images, report paired fidelity with one common protocol and compare models whose training assumptions match the track. For real degraded images, inspect crops, collect suitable perceptual or human assessments, and use paired scores only where aligned references exist.
- Produce a results table, linked-zoom comparisons, a runtime and memory table, and three explained failure cases. Publish configuration, dataset provenance, seeds, checkpoints, and execution steps.
- Write the final discussion around three questions. Where did each method improve reconstruction? Which details had independent evidence? What did each improvement cost in time and memory?

### 36. Open questions and a guide to reading papers

- Explore performance under unseen degradations, calibration of uncertainty, controlling invented detail, faithful recovery at large scales, temporal consistency, and efficiency on limited hardware.
- Extract the task definition, observation model, prior or architecture, training data, inference cost, evaluation protocol, ablations, failure cases, and reproducibility details from every paper.
- Trace one idea across eras. Compare classical back-projection with a learned back-projection network, internal patch recurrence with ZSSR, and channel attention with spatial self-attention.

## Historical timeline for the site

| Period | Representative milestones | Why this belongs in the timeline |
| --- | --- | --- |
| Before and alongside early SR | Sampling theory, reconstruction filters, interpolation, and image restoration | Establishes the signal-processing tools and baselines. |
| 1984–1990s | Tsai and Huang’s frequency-domain multi-frame reconstruction, then spatial-domain methods such as Irani and Peleg’s iterative approach | Shows how several observations can contribute complementary measurements. |
| 2000s–early 2010s | Example-based SR, internal patch recurrence, sparse coding, and anchored regression | Explains how single-image methods began estimating missing detail from learned or recurring patterns. |
| 2014–2018 | SRCNN, VDSR, FSRCNN, ESPCN, EDSR, RDN, and RCAN. SRGAN and ESRGAN develop a perceptual branch in parallel. | Connects end-to-end CNNs, fast upsampling, deeper feature extraction, and perceptual training. |
| 2018–2021 | ZSSR, practical blind degradation pipelines, and Real-ESRGAN | Makes input-specific adaptation and unknown degradation explicit. |
| 2021–2023 | IPT, SwinIR, HAT, and early diffusion SR such as SR3 | Shows how spatial attention and conditional generative modeling became distinct lines of work. |
| 2023–2026 | Faster diffusion, restoration with pretrained priors, state-space backbones, and controllable one-step diffusion transformers | Illustrates recent work on efficiency, fidelity, and control. |

## Repeatable page design

- Open with a crop or experiment, one question, and prerequisites.
- Explain the method in plain language. Then show its input, output, assumptions, and processing flow.
- Add a toy example, a tensor-shape walkthrough or equation, and minimal pseudocode as appropriate.
- Include a lab with a fixed input and expected observations, followed by success cases and failure cases.
- Close with a quick check, a small implementation task, and one or two primary readings.
- Use a linked before/after zoom, a degradation playground, a subpixel-shift explorer, a PixelShuffle animation, and a final benchmark explorer where interaction adds understanding.

## Appendices and reference pages

- **Math refresher.** Discrete convolution, Fourier transforms, sampling, least squares, probability and MAP estimation, gradients, loss functions, and attention notation.
- **Glossary.** LR, HR, PSF, scale factor, prior, residual, receptive field, registration, real-world SR, non-blind SR, feature loss, and data consistency.
- **Architecture atlas.** For each method, record its key idea, task, training regime, scale support, main cost, and paper link.
- **Benchmark recipes.** Publish generation scripts, metrics and rounding conventions, split definitions, qualitative sample lists, and hardware details.
- **Troubleshooting.** Diagnose mismatched image dimensions, range or color errors, metrics below bicubic, seams, ringing, excessive texture, ghosting, and flicker.
- **Exercise solutions.** Include worked solutions for bilinear interpolation, complementary subpixel samples, PSNR, PixelShuffle shapes, and benchmark interpretation.

## Practical reading and implementation path

**First baseline.** Problem statement → sampling and degradation → interpolation → PSNR and visual comparison.

**First learned model.** Paired patches → SRCNN → PixelShuffle → EDSR-style network → a reproducible evaluation.

**Advanced comparisons.** Classical priors and patch learning → GANs and blind SR → SwinIR → conditioned diffusion → deployment and capstone.

**Running lesson.** At every stage, ask where the proposed HR detail comes from. It may come from nearby observed pixels, multiple shifted measurements, repeated patterns, training examples, or a learned generative prior.
