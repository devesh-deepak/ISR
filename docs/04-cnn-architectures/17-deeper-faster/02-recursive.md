---
description: "Can we get depth without adding parameters by reusing the same layers?"
status: planned
---

# Recursive networks: DRCN, DRRN, and MemNet

*Can we get depth without adding parameters by reusing the same layers?*
{ .bb-lead }

**Before this:** [17.1 VDSR](01-vdsr.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Weight sharing across recursions and the parameter–depth trade-off.
    - DRCN: recursive supervision and skip connections to ease training.
    - DRRN's recursive residual units and MemNet's gated memory blocks.
    - Why recursion saves parameters but not computation.

??? note "Further reading"

    - **Kim et al.** (CVPR 2016) — [*Deeply-Recursive Convolutional Network for Image Super-Resolution*](https://arxiv.org/abs/1511.04491)
    - **Tai, Yang & Liu** (CVPR 2017) — [*Image super-resolution via deep recursive residual network*](https://openaccess.thecvf.com/content_cvpr_2017/html/Tai_Image_Super-Resolution_via_CVPR_2017_paper.html)
    - **Tai et al.** (ICCV 2017) — [*MemNet: A Persistent Memory Network for Image Restoration*](https://arxiv.org/abs/1708.02209)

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
