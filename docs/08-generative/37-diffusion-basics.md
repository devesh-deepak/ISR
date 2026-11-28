---
description: "How can a model that only learns to remove a little noise generate a whole image?"
status: planned
---

# Diffusion models from scratch

*How can a model that only learns to remove a little noise generate a whole image?*
{ .bb-lead }

**Before this:** [12. Neural networks in one chapter](../03-dl-foundations/12-neural-networks.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Forward noise addition and the learned denoising (reverse) process.
    - The DDPM training objective (noise prediction) and its link to score matching.
    - Sampling: ancestral DDPM sampling, deterministic DDIM, and why the number of steps matters.
    - Conditioning: concatenation, cross-attention, classifier-free guidance, and ControlNet-style adapters.
    - Latent diffusion in a VAE latent space, and flow matching and rectified flow in brief.

    **Lab**

    - Train a tiny DDPM on 32 × 32 patches; visualize the forward process and samples at different step counts.

??? note "Further reading"

    - **Ho et al.** (NeurIPS 2020) — [*Denoising Diffusion Probabilistic Models*](https://arxiv.org/abs/2006.11239)
    - **Song et al.** (ICLR 2021) — [*Denoising Diffusion Implicit Models*](https://arxiv.org/abs/2010.02502)
    - **Song et al.** (ICLR 2021) — [*Score-Based Generative Modeling through Stochastic Differential Equations*](https://arxiv.org/abs/2011.13456)
    - **Rombach et al.** (CVPR 2022) — [*High-Resolution Image Synthesis with Latent Diffusion Models*](https://arxiv.org/abs/2112.10752)
    - **Lipman et al.** (ICLR 2023) — [*Flow Matching for Generative Modeling*](https://arxiv.org/abs/2210.02747)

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
