---
description: "What if we compared images in a pretrained network's feature space instead of pixel space?"
status: planned
---

# Perceptual and texture losses

*What if we compared images in a pretrained network's feature space instead of pixel space?*
{ .bb-lead }

**Before this:** [26. Perceptual losses & GANs](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Feature reconstruction loss with VGG features.
    - Texture (Gram-matrix) loss and adversarial training in EnhanceNet.
    - Which layer you match changes which detail you get.

??? note "Further reading"

    - **Johnson et al.** (ECCV 2016) — [*Perceptual Losses for Real-Time Style Transfer and Super-Resolution*](https://arxiv.org/abs/1603.08155)
    - **Sajjadi et al.** (ICCV 2017) — [*EnhanceNet: Single Image Super-Resolution Through Automated Texture Synthesis*](https://arxiv.org/abs/1612.07919)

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
