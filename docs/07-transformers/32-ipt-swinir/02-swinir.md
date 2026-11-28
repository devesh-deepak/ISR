---
description: "How does a windowed transformer reconstruct pixels?"
status: planned
---

# SwinIR: image restoration with Swin transformers

*How does a windowed transformer reconstruct pixels?*
{ .bb-lead }

**Before this:** [32. IPT & SwinIR](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Shallow convolutional features → residual Swin Transformer blocks → reconstruction head.
    - Shifted windows, padding, and two places where convolution still matters.
    - Classical, lightweight, and real-world variants, and Swin2SR as a follow-up.

??? note "Further reading"

    - **Liang et al.** (ICCVW 2021) — [*SwinIR: image restoration using Swin transformer*](https://openaccess.thecvf.com/content/ICCV2021W/AIM/papers/Liang_SwinIR_Image_Restoration_Using_Swin_Transformer_ICCVW_2021_paper.pdf)
    - **Conde et al.** (ECCVW 2022) — [*Swin2SR: SwinV2 Transformer for Compressed Image Super-Resolution and Restoration*](https://arxiv.org/abs/2209.11345)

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
