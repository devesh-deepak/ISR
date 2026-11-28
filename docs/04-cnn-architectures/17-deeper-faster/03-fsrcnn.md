---
description: "What if the network only upsampled at the very end?"
status: planned
---

# FSRCNN: compute in LR space

*What if the network only upsampled at the very end?*
{ .bb-lead }

**Before this:** [17. Deeper & faster CNNs](index.md) · [16. Where & how to upsample](../16-upsampling-layers.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Feature extraction and mapping in LR space, followed by a learned transposed convolution.
    - Shrinking and expanding layers (an hourglass) to cut cost.
    - Fine-tuning only the last layer to switch scale factors.

??? note "Further reading"

    - **Dong et al.** (ECCV 2016) — [*Accelerating the Super-Resolution Convolutional Neural Network*](https://arxiv.org/abs/1608.00367)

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
