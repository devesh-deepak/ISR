---
description: "How do we keep the realistic texture but lose the strange artifacts?"
status: planned
---

# Taming GAN artifacts: SFTGAN, RankSRGAN, SPSR, and LDL

*How do we keep the realistic texture but lose the strange artifacts?*
{ .bb-lead }

**Before this:** [26.3 ESRGAN](03-esrgan.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - Semantic priors with spatial feature transforms (SFTGAN), and the OST dataset.
    - Optimizing toward a learned ranker of perceptual metrics (RankSRGAN).
    - Gradient guidance to preserve structure (SPSR).
    - Locally discriminative learning with an artifact map (LDL).

??? note "Further reading"

    - **Wang et al.** (CVPR 2018) — [*Recovering Realistic Texture in Image Super-resolution by Deep Spatial Feature Transform*](https://arxiv.org/abs/1804.02815)
    - **Zhang et al.** (ICCV 2019) — [*RankSRGAN: Generative Adversarial Networks with Ranker for Image Super-Resolution*](https://arxiv.org/abs/1908.06382)
    - **Ma et al.** (CVPR 2020) — [*Structure-Preserving Super Resolution with Gradient Guidance*](https://arxiv.org/abs/2003.13081)
    - **Liang et al.** (CVPR 2022) — [*Details or Artifacts: A Locally Discriminative Learning Approach to Realistic Image Super-Resolution*](https://arxiv.org/abs/2203.09195)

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
