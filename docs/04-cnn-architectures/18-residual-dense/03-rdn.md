---
description: "Can every layer see every earlier layer's features?"
status: planned
---

# RDN: residual dense networks

*Can every layer see every earlier layer's features?*
{ .bb-lead }

**Before this:** [18.2 EDSR & MDSR](02-edsr-mdsr.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Dense feature reuse in residual dense blocks, and contiguous memory.
    - Local and global feature fusion.
    - SRDenseNet as a precursor.

??? note "Further reading"

    - **Zhang et al.** (CVPR 2018) — [*Residual dense network for image super-resolution*](https://openaccess.thecvf.com/content_cvpr_2018/html/Zhang_Residual_Dense_Network_CVPR_2018_paper.html)
    - **Tong, Li, Liu & Gao** (ICCV 2017) — [*Image super-resolution using dense skip connections*](https://openaccess.thecvf.com/content_ICCV_2017/papers/Tong_Image_Super-Resolution_Using_ICCV_2017_paper.pdf)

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
