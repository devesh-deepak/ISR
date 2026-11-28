# Outline review: v1 → v2

The original outline (`Image_Super_Resolution_Web_Notes_Outline.md`, left unchanged) became the syllabus of the site.
This file records what was kept, what changed, and why. The full revised outline is the **Full syllabus** page
(`docs/00-start-here/syllabus.md`).

## What v1 already did well (kept)

- It opens with a precise problem statement and the core ambiguity (flat patch versus checkerboard).
- The historical timeline is separate from the teaching order.
- One running question ties the guide together: *where does the proposed HR detail come from?*
- Every chapter has a lab with fixed inputs, plus a repeatable page design.
- Evaluation is a first-class topic (protocol, efficiency, perception versus distortion), and coverage runs up to 2026.

All v1 bullets were carried into the new pages, mostly word for word, as learning goals and labs.

## Problems found and how v2 fixes them

| Problem in v1 | Change in v2 |
| --- | --- |
| Chapters bundled 3–6 algorithms (e.g., ch. 14 VDSR + FSRCNN + ESPCN; ch. 28 six diffusion models), too much for one sitting | One page per algorithm or tight family: 37 chapters (0–36) → 60 chapters (0–59), 151 pages, about one page per study day |
| PSNR/SSIM first appeared in ch. 18, but labs compared methods numerically from ch. 5 | New ch. 6 *Measuring quality, part 1* right after interpolation; Part V keeps advanced metrics and protocol |
| Deep learning started at convolution, which is too fast for beginners | New ch. 12 *Neural networks in one chapter* |
| No setup step; the resize-implementation trap (a top cause of irreproducible numbers) appeared only in ch. 17 | New 0.3 *Toolkit and running examples* |
| The MMSE / MAP / posterior-sampling distinction was implicit | Made explicit in ch. 4, together with the null space of the degradation operator; reused in ch. 25, 39, and 43 |
| No explanation of *why* the field moved from reconstruction to learning | New ch. 9 *Priors and the limits of reconstruction* (Baker & Kanade 2002; Lin & Shum 2004) |
| Diffusion basics were compressed into SR3 | New ch. 37 *Diffusion models from scratch* |
| Training-free diffusion solvers missing, though they connect Part I's inverse problem to diffusion | New ch. 39 (ILVR, DDRM, DDNM, DPS, GDP) |
| Generative priors before diffusion missing | New ch. 30 (PULSE, GLEAN, codebook priors, explorable SR) |
| Hallucination and trust only touched in passing | New ch. 43 *Hallucination and uncertainty* and ch. 57 *Trust and ethics* |
| Interpretability (LAM), which motivated HAT, missing | New 33.1 |
| Domain-specific SR packed into one chapter | Own chapters: faces, text, remote sensing, medical/scientific, other modalities, task-driven (45–51) |
| Industry upscaling (games, streaming, phones) absent | New ch. 54 and 52.1 (handheld multi-frame SR) |
| Pixel coordinate conventions, BI/BD/DN benchmark degradations, and the camera ISP absent | Added to ch. 1 and 3 |
| MambaIR filed under "other backbones" | Moved to Part VII as ch. 35, next to the transformers it competes with |
| SRFlow filed under "other backbones" | Opens Part VIII as ch. 36: the move from one answer to a distribution |
| Arbitrary-scale SR and RefSR sat inside the diffusion part | New Part IX (they are not diffusion-specific) |
| Part IX mixed burst, video, deployment, and capstone | Split into Part X (burst, video, real time, deployment) and Part XI (capstone, ethics, open problems, reading papers) |
| One link was dead: Freeman et al. 2002 PDF on `vision.csee.wvu.edu` | Replaced with DOI 10.1109/38.988747 |

## Methods added

Classical: NEDI and directional interpolation, Lanczos and B-splines, POCS, Huber-MRF and TV priors, nonlocal-means
SR, kernel regression, gradient-profile prior, neighbor embedding, Zeyde, kernel ridge regression, A+, SR forests,
RAISR, local self-examples, transformed self-exemplars.

CNN era: DRCN, DRRN, MemNet, SRDenseNet, SAN, HAN, CSNLN, NLSN, SRFBN, IDN, RFDN, RLFN, ECBSR, SAFMN, SPAN.

Perceptual and real-world: perceptual loss (Johnson), EnhanceNet, SFTGAN, RankSRGAN, SPSR, LDL, SRMD, IKC, DAN, DASR,
MANet, DCLS, MZSR, RealSR (kernel and noise injection), unpaired methods (Bulat et al., CinCGAN, frequency
separation), DPSR, DPIR, USRNet, real-pair capture (SR-RAW, DRealSR).

Transformers and backbones: Swin2SR, ESRT, ELAN, Omni-SR, CAT, DAT, ART, SRFormer, GRL, DRCT, ATD.

Generative: HCFlow, SRDiff, cascaded diffusion, DiffBIR, PASD, SeeSR, SUPIR, CCSR, DreamClear, AddSR, S3Diff, InvSR,
PiSA-SR, DiT4SR, Hallucination Score.

Arbitrary scale and reference: ArbSR, LTE, CiaoSR, SRNO, LINF, CLIT, IDM, Gaussian-splatting SR (GaussianSR, GSASR),
CrossNet, SRNTT, TTSR, MASA-SR, C2-Matching, DATSR.

Burst and video: HDR+, handheld multi-frame SR, deep reparametrization, BIPNet, Burstormer, VESPCN, TOFlow, TDAN,
EDVR, FRVSR, RBPN, BasicVSR, VRT, RVRT, TecoGAN, RealBasicVSR, Upscale-A-Video, MGLD-VSR, STAR, SeedVR, SeedVR2.

## Where each v1 chapter went

| v1 | v2 |
| --- | --- |
| 0 Problem statement | 0.1, plus new 0.2 (history) and 0.3 (toolkit) |
| 1–4 Image formation | 1–4 (same order, extended) |
| 5 Interpolation | 5 (5.1–5.4), then new 6 (PSNR and SSIM) |
| 6 Multi-frame reconstruction | 7 |
| 7 Spatial-domain reconstruction and priors | 8 (8.1–8.5) and 9 |
| 8 Example-based SISR | 10 (10.1–10.3) |
| 9 Sparse coding and local regression | 11 (11.1–11.4) |
| 10 CNN concepts | 13, after new 12 (neural networks) |
| 11 Train and validate | 14 |
| 12 Where upsampling happens | 15 |
| 13 SRCNN | 16 |
| 14 Deeper and faster CNNs | 17 (17.1–17.4) |
| 15 Residual, dense, channel attention | 18 (18.1–18.3) and 19 (19.1–19.3) |
| 16 Progressive, feedback, lightweight | 20 (20.1–20.3) and 21 (21.1–21.4) |
| 17 Datasets | 22 |
| 18 Metrics | 6 (basics) and 23 |
| 19 Protocol | 24 |
| 20 Perceptual quality | 25 and 26 (26.1–26.4) |
| 21 Blind SR | 27 (27.1–27.4) |
| 22 Real degradations | 28 (28.1–28.3) |
| 23 Other formulations | 29 (29.1–29.3); new 30 (generative priors) |
| 24 Attention | 31 |
| 25 IPT to SwinIR | 32 (32.1–32.2) |
| 26 HAT, hybrids, efficient | 33 (33.1–33.2) and 34 (34.1–34.4) |
| 27 SR3 | 37 (diffusion basics) and 38 (38.1–38.2) |
| 28 Pretrained priors, fast and controllable diffusion | 40, 41, and 42 (ODTSR is 42.2) |
| 29 Continuous and arbitrary-scale | 44 (44.1–44.4) |
| 30 Other backbones and output distributions | 35 (Mamba), 36 (SRFlow), 42 (generative controls) |
| 31 Reference, domain, task-aware | 45–51 |
| 32 Burst | 52 (52.1–52.2) |
| 33 Video | 53 (53.1–53.4) |
| 34 Deployment | 55, after new 54 (real-time upscaling) |
| 35 Capstone | 56 |
| 36 Open questions and reading papers | 58 and 59, after new 57 (trust and ethics) |
| Historical timeline | 0.2 |
| Repeatable page design | *How to use these notes* and `templates/page-template.md` |
| Appendices | Reference tab: math, notation, glossary, atlas, recipes, troubleshooting, solutions, reading list, resources, style guide |
| Practical reading path | Roadmap with five tracks |

## Reference checks

All 267 references were checked when v2 was written. arXiv IDs were confirmed against the arXiv API, DOIs against
Crossref, and every other URL with an HTTP request. Titles and first authors in the reading lists come straight from
arXiv metadata. Venues for 2024–2026 papers were confirmed on CVF Open Access or in the arXiv metadata; a few recent
preprints whose venue could not be confirmed are labelled "arXiv" with their year.
