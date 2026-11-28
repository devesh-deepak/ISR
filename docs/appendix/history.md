---
description: "How did the field move from interpolation to diffusion models, and why in that order?"
status: done
---

# A short history of super-resolution

Super-resolution started in 1984 with several shifted photos of the same scene, and reached diffusion models
forty years later. The table follows the main sources of new detail in the order they appeared.

| Period | Milestones | Why it matters |
| --- | --- | --- |
| Before 1984 | Sampling theory (Shannon, 1949), cubic convolution interpolation (Keys, 1981), image restoration | The tools and baselines everything else is measured against |
| 1984–1990s | Multi-frame reconstruction (Tsai and Huang, 1984), projection onto convex sets (1989), iterative back-projection (Irani and Peleg, 1991), MAP estimation (1996) | Several observations add real measurements |
| 2000s–early 2010s | Limits of reconstruction (2002), example-based SR (2002), neighbor embedding (2004), internal patch recurrence (2009), sparse coding (2008–2010), anchored regression (2013–2014), RAISR (2016) | Single images borrow detail from learned or recurring patterns |
| 2014–2018 | SRCNN, VDSR, FSRCNN, ESPCN, EDSR, RDN, RCAN; SRGAN and ESRGAN start the perceptual branch | End-to-end CNNs, fast upsampling, deeper networks, realistic textures |
| 2018–2021 | SRMD, ZSSR, KernelGAN, USRNet, BSRGAN, Real-ESRGAN | Unknown and realistic degradations become the main problem |
| 2021–2023 | IPT, SwinIR, HAT; LIIF for arbitrary scales; SR3 and training-free diffusion solvers (DDRM, DPS) | Attention and generative models split into separate lines of work |
| 2023–2026 | Text-to-image priors (StableSR, DiffBIR, SUPIR), one-step diffusion (ResShift, OSEDiff, TSD-SR), MambaIR, controllable diffusion transformers (ODTSR) | Speed, fidelity control, and trust in generated detail |

## Teaching order is not historical order

The course starts with one small image and a bicubic baseline, because that is the quickest way to see the problem.
Multi-frame reconstruction, where the field began, comes early in the core course because it makes the value of extra
measurements concrete. Burst and video SR return near the end, once the single-image ideas are in place. The
[course plan](../00-start-here/course-plan.md) lists every part.

## The community that shaped the field

- **NTIRE** (New Trends in Image Restoration and Enhancement), a CVPR workshop that has run SR challenges since 2017 and introduced the DIV2K dataset.
- **PIRM 2018**, the ECCV challenge that ranked perceptual SR methods by both accuracy and realism.
- **AIM** (Advances in Image Manipulation), ICCV and ECCV workshops with SR challenges from 2019 to 2022.
- **Mobile AI**, CVPR workshop challenges on efficient on-device models since 2021.

??? note "Further reading"

    - **Nasrollahi & Moeslund** (Machine Vision and Applications 2014) — [*Super-resolution: a comprehensive survey*](https://doi.org/10.1007/s00138-014-0623-4)
    - **Yang, Ma & Yang** (ECCV 2014) — [*Single-Image Super-Resolution: A Benchmark*](https://doi.org/10.1007/978-3-319-10593-2_25)
