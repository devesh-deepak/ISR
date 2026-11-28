---
description: "Why does predicting only the missing detail make a 20-layer network trainable?"
status: planned
---

# VDSR: very deep residual learning

*Why does predicting only the missing detail make a 20-layer network trainable?*
{ .bb-lead }

**Before this:** [17. Deeper & faster CNNs](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Deeper features (20 layers of 3 × 3 convolutions) and global image residual learning.
    - High learning rates with adjustable gradient clipping.
    - One network for several scales by training on mixed scale factors.

??? note "Further reading"

    - **Kim, Lee & Lee** (CVPR 2016) — [*Accurate image super-resolution using very deep convolutional networks*](https://openaccess.thecvf.com/content_cvpr_2016/html/Kim_Accurate_Image_Super-Resolution_CVPR_2016_paper.html)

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
