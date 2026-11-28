---
description: "How do we restore real, compressed videos and keep generated detail stable over time?"
status: planned
---

# Real-world and generative video SR

*How do we restore real, compressed videos and keep generated detail stable over time?*
{ .bb-lead }

**Before this:** [53.2 Recurrent methods](02-recurrent.md) · [40. Text-to-image priors](../../08-generative/40-t2i-priors/index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - Temporal coherence for GANs (TecoGAN) and the trade-offs of real-world VSR (RealBasicVSR).
    - Diffusion-based VSR: Upscale-A-Video and motion-guided latent diffusion (MGLD-VSR).
    - Text-to-video priors (STAR) and diffusion-transformer video restoration (SeedVR, SeedVR2).

??? note "Further reading"

    - **Chu et al.** (ACM TOG 2020) — [*Learning Temporal Coherence via Self-Supervision for GAN-based Video Generation*](https://arxiv.org/abs/1811.09393)
    - **Chan et al.** (CVPR 2022) — [*Investigating Tradeoffs in Real-World Video Super-Resolution*](https://arxiv.org/abs/2111.12704)
    - **Zhou et al.** (CVPR 2024) — [*Upscale-A-Video: Temporal-Consistent Diffusion Model for Real-World Video Super-Resolution*](https://arxiv.org/abs/2312.06640)
    - **Yang et al.** (ECCV 2024) — [*Motion-Guided Latent Diffusion for Temporally Consistent Real-world Video Super-resolution*](https://arxiv.org/abs/2312.00853)
    - **Xie et al.** (ICCV 2025) — [*STAR: Spatial-Temporal Augmentation with Text-to-Video Models for Real-World Video Super-Resolution*](https://arxiv.org/abs/2501.02976)
    - **Wang et al.** (CVPR 2025) — [*SeedVR: Seeding Infinity in Diffusion Transformer Towards Generic Video Restoration*](https://arxiv.org/abs/2501.01320)
    - **Wang et al.** (ICLR 2026) — [*SeedVR2: One-Step Video Restoration via Diffusion Adversarial Post-Training*](https://arxiv.org/abs/2506.05301)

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
