---
description: "Can a new patch be written as a weighted mix of its nearest training patches?"
status: planned
---

# Neighbor embedding

*Can a new patch be written as a weighted mix of its nearest training patches?*
{ .bb-lead }

**Before this:** [10. Example-based SR](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Locally linear embedding intuition: LR and HR patch manifolds share local geometry.
    - Compute reconstruction weights from K nearest LR neighbors and apply them to the HR neighbors.
    - Nonnegative neighbor embedding, the paper that introduced the Set5 benchmark.

??? note "Further reading"

    - **Chang, Yeung & Xiong** (CVPR 2004) — [*Super-resolution through neighbor embedding*](https://doi.org/10.1109/CVPR.2004.1315043)
    - **Bevilacqua et al.** (BMVC 2012) — [*Low-complexity single-image super-resolution based on nonnegative neighbor embedding*](https://doi.org/10.5244/C.26.135)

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
