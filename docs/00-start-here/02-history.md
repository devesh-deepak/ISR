---
description: "How did the field move from interpolation to diffusion models, and why in that order?"
status: draft
---

# A short history of super-resolution

**Guiding question.** How did the field move from interpolation to diffusion models, and why in that order?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [0.1 What is super-resolution?](01-problem-statement.md)

## Timeline

| Period | Representative milestones | Why it belongs in the story |
| --- | --- | --- |
| Before 1984 | Sampling theory (Shannon, 1949), reconstruction filters, cubic convolution interpolation (Keys, 1981), and image restoration | Establishes the signal-processing tools and baselines. |
| 1984–1990s | Tsai and Huang's frequency-domain multi-frame reconstruction (1984), then spatial-domain methods: POCS (1989), Irani and Peleg's iterative back-projection (1991), and MAP estimation (1996) | Shows how several observations can contribute complementary measurements. |
| 2000s–early 2010s | Limits of reconstruction (2002), example-based SR (2002), neighbor embedding (2004), internal patch recurrence (2009), sparse coding (2008–2010), anchored regression (2013–2014), and RAISR (2016) | Explains how single-image methods began estimating missing detail from learned or recurring patterns. |
| 2014–2018 | SRCNN, VDSR, FSRCNN, ESPCN, EDSR, RDN, and RCAN. SRGAN and ESRGAN develop a perceptual branch in parallel. | Connects end-to-end CNNs, fast upsampling, deeper feature extraction, and perceptual training. |
| 2018–2021 | SRMD, ZSSR, KernelGAN, USRNet, BSRGAN, and Real-ESRGAN | Makes input-specific adaptation and unknown degradation explicit. |
| 2021–2023 | IPT, SwinIR, and HAT; LIIF for arbitrary scales; SR3 and training-free diffusion solvers such as DDRM and DPS | Shows how spatial attention and conditional generative modeling became distinct lines of work. |
| 2023–2026 | Text-to-image priors (StableSR, DiffBIR, SUPIR), few- and one-step diffusion (ResShift, OSEDiff, TSD-SR), state-space backbones (MambaIR), and controllable one-step diffusion transformers (ODTSR) | Illustrates recent work on efficiency, fidelity, and control. |

## Teaching order is not historical order

These notes introduce multi-frame reconstruction early, because it is where super-resolution began and because it makes
the role of extra measurements concrete. They then follow single-image methods from interpolation to diffusion, and return
to burst and video SR in Part X, once the single-image concepts are in place. The [roadmap](roadmap.md) shows the
dependencies between parts.

## The community that shaped the field

- **NTIRE** (New Trends in Image Restoration and Enhancement), a CVPR workshop that has run SR challenges since 2017 and introduced the DIV2K dataset.
- **PIRM 2018**, the ECCV workshop challenge that ranked perceptual SR methods in perception–distortion regions.
- **AIM** (Advances in Image Manipulation), ICCV and ECCV workshops with SR challenges from 2019 to 2022.
- **Mobile AI**, CVPR workshop challenges on efficient on-device models since 2021.

## Still to write

- For each era, name the dominant source of new detail and the method that made it practical.
- Explain why the teaching order of these notes differs from the historical order.
- Know the challenges that shaped the field: NTIRE (since 2017), PIRM 2018, AIM (2019–2022), and Mobile AI.

## Primary reading

- **Nasrollahi & Moeslund** (Machine Vision and Applications 2014) — [*Super-resolution: a comprehensive survey*](https://doi.org/10.1007/s00138-014-0623-4)
- **Yang, Ma & Yang** (ECCV 2014) — [*Single-Image Super-Resolution: A Benchmark*](https://doi.org/10.1007/978-3-319-10593-2_25)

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
