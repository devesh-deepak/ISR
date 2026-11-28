---
description: "Can a network be trained on the test image alone?"
status: planned
---

# ZSSR: zero-shot super-resolution

*Can a network be trained on the test image alone?*
{ .bb-lead }

**Before this:** [27. Blind SR](index.md) · [10.3 Internal self-similarity](../../02-classical/10-example-based/03-self-similarity.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Internal recurrence: similar patches inside the input image itself.

    **Learning goals**

    - Use ZSSR to revisit internal patch recurrence: train an image-specific CNN on downscaled copies of the input.
    - Handling a known or estimated kernel at test time.
    - The cost of training at inference time, and meta-learning (MZSR) to make it fast.

??? note "Further reading"

    - **Shocher, Cohen & Irani** (CVPR 2018) — [*"Zero-shot" super-resolution using deep internal learning*](https://openaccess.thecvf.com/content_cvpr_2018/html/Shocher_Zero-Shot_Super-Resolution_Using_CVPR_2018_paper.html)
    - **Soh et al.** (CVPR 2020) — [*Meta-Transfer Learning for Zero-Shot Super-Resolution*](https://arxiv.org/abs/2002.12213)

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
