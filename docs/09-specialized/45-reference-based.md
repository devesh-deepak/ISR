---
description: "If we have a related high-resolution photo, how do we borrow its detail safely?"
status: planned
---

# Reference-based SR

*If we have a related high-resolution photo, how do we borrow its detail safely?*
{ .bb-lead }

**Before this:** [10. Example-based SR](../02-classical/10-example-based/index.md) · [19.3 Non-local attention](../04-cnn-architectures/19-attention-cnns/03-non-local.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A separate high-resolution reference image with related content.
    **Era:** 2018–2022

    **Learning goals**

    - Compare a retrieved or supplied HR reference with internal examples.
    - Explain correspondence, feature transfer, and the risk of copying incorrect detail.
    - CrossNet (flow-based warping), SRNTT (neural texture transfer and the CUFED5 benchmark), TTSR (texture transformer), MASA-SR, C2-Matching, and DATSR.
    - Practical settings: dual-camera phones (wide and telephoto), video key frames, and photo collections.

??? note "Further reading"

    - **Zheng et al.** (ECCV 2018) — [*CrossNet: An End-to-end Reference-based Super Resolution Network using Cross-scale Warping*](https://arxiv.org/abs/1807.10547)
    - **Zhang et al.** (CVPR 2019) — [*Image Super-Resolution by Neural Texture Transfer*](https://arxiv.org/abs/1903.00834)
    - **Yang et al.** (CVPR 2020) — [*Learning Texture Transformer Network for Image Super-Resolution*](https://arxiv.org/abs/2006.04139)
    - **Jiang et al.** (CVPR 2021) — [*Robust Reference-based Super-Resolution via C2-Matching*](https://arxiv.org/abs/2106.01863)
    - **Cao et al.** (ECCV 2022) — [*Reference-based Image Super-Resolution with Deformable Attention Transformer*](https://arxiv.org/abs/2207.11938)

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
