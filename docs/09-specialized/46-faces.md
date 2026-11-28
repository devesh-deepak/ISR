---
description: "How do strong face priors restore detail, and how do they go wrong?"
status: planned
---

# Face super-resolution and restoration

*How do strong face priors restore detail, and how do they go wrong?*
{ .bb-lead }

**Before this:** [30. Generative priors before diffusion](../06-perceptual-real-world/30-generative-priors/index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - Face hallucination: from class-specific priors to learned models.
    - Geometric priors: landmarks and parsing maps (FSRNet).
    - Generative priors (GPEN, GFPGAN) and codebook priors (VQFR, CodeFormer).
    - Identity preservation (face-recognition similarity) versus realism, and fairness across demographic groups.

??? note "Further reading"

    - **Liu, Shum & Freeman** (IJCV 2007) — [*Face hallucination: theory and practice*](https://doi.org/10.1007/s11263-006-0029-5)
    - **Chen et al.** (CVPR 2018) — [*FSRNet: End-to-End Learning Face Super-Resolution with Facial Priors*](https://arxiv.org/abs/1711.10703)
    - **Wang et al.** (CVPR 2021) — [*Towards Real-World Blind Face Restoration with Generative Facial Prior*](https://arxiv.org/abs/2101.04061)
    - **Yang et al.** (CVPR 2021) — [*GAN Prior Embedded Network for Blind Face Restoration in the Wild*](https://arxiv.org/abs/2105.06070)
    - **Gu et al.** (ECCV 2022) — [*VQFR: Blind Face Restoration with Vector-Quantized Dictionary and Parallel Decoder*](https://arxiv.org/abs/2205.06803)
    - **Zhou et al.** (NeurIPS 2022) — [*Towards Robust Blind Face Restoration with Codebook Lookup Transformer*](https://arxiv.org/abs/2206.11253)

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
