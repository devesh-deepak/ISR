---
description: "What does each metric actually reward, and when does it mislead?"
status: planned
---

# Measuring fidelity, perceptual quality, and cost

*What does each metric actually reward, and when does it mislead?*
{ .bb-lead }

**Before this:** [6. Measuring quality: PSNR & SSIM](../02-classical/06-first-metrics.md) · [22. Datasets & benchmarks](22-datasets.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - **Paired fidelity.** MAE, MSE, PSNR, SSIM, and MS-SSIM, and the implementation differences between libraries.
    - **Perceptual comparison.** LPIPS and DISTS for paired feature-space comparison. Distribution-level metrics such as FID and KID, and why an aggregate score has limited meaning on a tiny set.
    - **Unpaired assessment.** Cautious use of no-reference metrics (NIQE, BRISQUE, Ma, PI, and learned scorers such as MUSIQ, MANIQA, CLIP-IQA, TOPIQ, and Q-Align) alongside user preference studies, source consistency checks, and inspected crops.
    - **Efficiency.** Parameters, MACs or FLOPs with the counting convention, inference latency, peak memory, input and output sizes, hardware, and precision. Distinguish measured speed from theoretical work.

    **Lab**

    - Score bicubic, a PSNR-oriented CNN, and a GAN-based model with pyiqa on the same crops. Find a case where the metrics disagree with your eyes.

??? note "Further reading"

    - **Zhang et al.** (CVPR 2018) — [*The Unreasonable Effectiveness of Deep Features as a Perceptual Metric*](https://arxiv.org/abs/1801.03924)
    - **Ding et al.** (TPAMI 2022) — [*Image Quality Assessment: Unifying Structure and Texture Similarity*](https://arxiv.org/abs/2004.07728)
    - **Mittal, Soundararajan & Bovik** (IEEE SPL 2013) — [*Making a 'completely blind' image quality analyzer (NIQE)*](https://doi.org/10.1109/LSP.2012.2227726)
    - **Ma et al.** (CVIU 2017) — [*Learning a No-Reference Quality Metric for Single-Image Super-Resolution*](https://arxiv.org/abs/1612.05890)
    - **Wu et al.** (ICML 2024) — [*Q-Align: Teaching LMMs for Visual Scoring via Discrete Text-Defined Levels*](https://arxiv.org/abs/2312.17090)

<!--
WRITING TEMPLATE (invisible on the site; the full template is in templates/page-template.md)
Only pages with `status: done` are published. Set `status: draft` while you write.
The plan box above is an author note: it is never published, so keep it or delete it.
Lessons add `hide: [footer]` to the front matter and end with one Next block. Readers should meet the title, a
two-sentence lead, and then the first example or action; keep "Before this" only if the page needs a file or idea
from an earlier one.

## <What to look for: name the example>

## <Try it: name the action>

??? question "Quick check"

## How it works

## Common pitfalls

**Next →** [Next page](../path.md)
{ .bb-next }
-->
