---
description: "Can attention fit in a lightweight SR budget?"
status: planned
---

# Efficient transformers: ESRT, ELAN, and Omni-SR

*Can attention fit in a lightweight SR budget?*
{ .bb-lead }

**Before this:** [34. The SR transformer family](index.md) · [21. Lightweight & mobile SR](../../04-cnn-architectures/21-lightweight/index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - ESRT: a lightweight CNN backbone plus an efficient transformer.
    - ELAN: grouped multi-scale self-attention with shared attention maps.
    - Omni-SR: omni self-attention across spatial and channel dimensions.

??? note "Further reading"

    - **Lu et al.** (CVPRW 2022) — [*Transformer for Single Image Super-Resolution*](https://arxiv.org/abs/2108.11084)
    - **Zhang et al.** (ECCV 2022) — [*Efficient Long-Range Attention Network for Image Super-resolution*](https://arxiv.org/abs/2203.06697)
    - **Wang et al.** (CVPR 2023) — [*Omni Aggregation Networks for Lightweight Image Super-Resolution*](https://arxiv.org/abs/2304.10244)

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
