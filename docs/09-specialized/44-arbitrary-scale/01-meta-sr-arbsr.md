---
description: "Can a small network predict the upsampling filter weights for any scale?"
status: planned
---

# Scale-conditioned upsampling: Meta-SR and ArbSR

*Can a small network predict the upsampling filter weights for any scale?*
{ .bb-lead }

**Before this:** [44. Arbitrary-scale SR](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - The meta-upscale module: predict filter weights from the relative position and the scale.
    - ArbSR: scale-aware convolutions and asymmetric (different horizontal and vertical) scales.

??? note "Further reading"

    - **Hu et al.** (CVPR 2019) — [*Meta-SR: A Magnification-Arbitrary Network for Super-Resolution*](https://arxiv.org/abs/1903.00875)
    - **Wang et al.** (ICCV 2021) — [*Learning A Single Network for Scale-Arbitrary Super-Resolution*](https://arxiv.org/abs/2004.03791)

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
