---
description: "Why did removing batch normalization make SR networks better?"
status: planned
---

# EDSR and MDSR: enhanced deep residual networks

*Why did removing batch normalization make SR networks better?*
{ .bb-lead }

**Before this:** [18.1 SRResNet](01-srresnet.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Removing batch normalization, residual scaling, and the L1 loss.
    - Scaling width and depth; pretraining at ×2 to initialize ×3 and ×4.
    - MDSR: a multiscale design with a shared body and scale-specific heads.
    - Geometric self-ensemble (EDSR+) and the NTIRE 2017 win.

??? note "Further reading"

    - **Lim et al.** (CVPRW 2017) — [*Enhanced deep residual networks for single image super-resolution*](https://openaccess.thecvf.com/content_cvpr_2017_workshops/w12/html/Lim_Enhanced_Deep_Residual_CVPR_2017_paper.html)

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
