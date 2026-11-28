---
description: "Can an image be stored as a function you can query at any coordinate?"
status: planned
---

# LIIF: local implicit image functions

*Can an image be stored as a function you can query at any coordinate?*
{ .bb-lead }

**Before this:** [44. Arbitrary-scale SR](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - An encoder produces a feature map; an MLP decodes the RGB value at any continuous coordinate.
    - Feature unfolding, local ensemble, and cell decoding.
    - Generalization to scales far beyond training.

??? note "Further reading"

    - **Chen, Liu & Wang** (CVPR 2021) — [*Learning continuous image representation with local implicit image function*](https://openaccess.thecvf.com/content/CVPR2021/html/Chen_Learning_Continuous_Image_Representation_With_Local_Implicit_Image_Function_CVPR_2021_paper.html)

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
