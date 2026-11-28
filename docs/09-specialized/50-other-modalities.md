---
description: "What new information, and what new constraints, come with other sensors and geometries?"
status: planned
---

# Depth, thermal, stereo, light-field, and 360° SR

*What new information, and what new constraints, come with other sensors and geometries?*
{ .bb-lead }

**Before this:** [3. The forward degradation model](../01-image-formation/03-degradation-model.md) · [18. Residual & dense backbones](../04-cnn-architectures/18-residual-dense/index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Guided depth SR using an aligned RGB image (deformable kernel networks).
    - Thermal SR and the PBVS thermal challenges.
    - Stereo SR with parallax attention (PASSRnet, NAFSSR).
    - Light-field SR by spatial–angular disentangling (DistgSSR).
    - Omnidirectional (360°) SR with distortion-aware transformers (OSRT).

??? note "Further reading"

    - **Kim et al.** (IJCV 2021) — [*Deformable kernel networks for guided depth map upsampling*](https://arxiv.org/abs/1903.11286)
    - **Wang et al.** (CVPR 2019) — [*Learning Parallax Attention for Stereo Image Super-Resolution*](https://arxiv.org/abs/1903.05784)
    - **Chu et al.** (CVPRW 2022) — [*NAFSSR: Stereo Image Super-Resolution Using NAFNet*](https://arxiv.org/abs/2204.08714)
    - **Wang et al.** (TPAMI 2022) — [*Disentangling Light Fields for Super-Resolution and Disparity Estimation*](https://arxiv.org/abs/2202.10603)
    - **Yu et al.** (CVPR 2023) — [*OSRT: Omnidirectional Image Super-Resolution with Distortion-aware Transformer*](https://arxiv.org/abs/2302.03453)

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
