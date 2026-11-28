---
description: "If we know or can estimate the kernel and noise level, how do we tell the network?"
status: planned
---

# SRMD: conditioning on the degradation

*If we know or can estimate the kernel and noise level, how do we tell the network?*
{ .bb-lead }

**Before this:** [27. Blind SR](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Degradation maps: kernel PCA codes and the noise level, stretched to image size and concatenated with the input.
    - One network for many degradations; non-blind SR as a building block for blind SR.

??? note "Further reading"

    - **Zhang et al.** (CVPR 2018) — [*Learning a Single Convolutional Super-Resolution Network for Multiple Degradations*](https://arxiv.org/abs/1712.06116)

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
