---
description: "How did one rearrangement layer make real-time video SR possible?"
status: planned
---

# ESPCN: efficient sub-pixel convolution

*How did one rearrangement layer make real-time video SR possible?*
{ .bb-lead }

**Before this:** [17.3 FSRCNN](03-fsrcnn.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - LR-space computation followed by subpixel convolution (PixelShuffle).
    - Why subpixel convolution is equivalent to a strided transposed convolution, but cheaper.
    - Real-time 1080p video SR on a 2016 GPU.

??? note "Further reading"

    - **Shi et al.** (CVPR 2016) — [*Real-time single image and video super-resolution using an efficient sub-pixel convolutional neural network*](https://openaccess.thecvf.com/content_cvpr_2016/papers/Shi_Real-Time_Single_Image_CVPR_2016_paper.pdf)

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
