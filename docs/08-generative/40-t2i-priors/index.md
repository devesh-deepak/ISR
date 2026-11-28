---
description: "Can a model trained on billions of images 'know' what the missing detail should look like?"
status: planned
---

# Text-to-image diffusion priors for real-world SR

*Can a model trained on billions of images 'know' what the missing detail should look like?*
{ .bb-lead }

**Before this:** [38. Conditional diffusion SR](../38-diffusion-sr/index.md) · [28. Modeling real degradations](../../06-perceptual-real-world/28-real-degradations/index.md)
{ .bb-prereq }

## Pages in this chapter

<!-- progress:here -->

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.
    **Era:** 2023–2024

    **Learning goals**

    - Adapting a pretrained latent diffusion model to restoration: ControlNet-style adapters, time-aware encoders, and feature wrapping.
    - Semantic prompts: tags and captions as extra conditioning.
    - Fidelity versus realism, color shifts, content consistency (CCSR), and data curation at scale (DreamClear).
    - The Stable Diffusion ×4 upscaler as a baseline.

??? note "Further reading"

    - **Sun et al.** (arXiv 2023) — [*Improving the Stability and Efficiency of Diffusion Models for Content Consistent Super-Resolution*](https://arxiv.org/abs/2401.00877)
    - **Ai et al.** (NeurIPS 2024) — [*DreamClear: High-Capacity Real-World Image Restoration with Privacy-Safe Dataset Curation*](https://arxiv.org/abs/2410.18666)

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
