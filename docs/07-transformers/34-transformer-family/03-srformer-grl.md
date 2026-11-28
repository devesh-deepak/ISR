---
description: "How can windows grow larger, or hierarchies be modeled explicitly, without exploding cost?"
status: planned
---

# SRFormer and GRL

*How can windows grow larger, or hierarchies be modeled explicitly, without exploding cost?*
{ .bb-lead }

**Before this:** [34. The SR transformer family](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Permuted self-attention: trade channels for larger windows (SRFormer).
    - Explicit modeling of global, regional, and local image hierarchies (GRL).

??? note "Further reading"

    - **Zhou et al.** (ICCV 2023) — [*SRFormerV2: Taking a Closer Look at Permuted Self-Attention for Image Super-Resolution*](https://arxiv.org/abs/2303.09735)
    - **Li et al.** (CVPR 2023) — [*Efficient and Explicit Modelling of Image Hierarchies for Image Restoration*](https://arxiv.org/abs/2303.00748)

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
