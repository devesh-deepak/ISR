---
description: "Can we precompute a small regressor per dictionary atom and skip sparse coding at test time?"
status: planned
---

# Anchored neighborhood regression: ANR and A+

*Can we precompute a small regressor per dictionary atom and skip sparse coding at test time?*
{ .bb-lead }

**Before this:** [11.1 Sparse coding](01-sparse-coding.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Kernel ridge regression for SR as a precursor.
    - Anchored neighborhood regression: one ridge regressor per anchor atom, precomputed offline.
    - A+: learn the regressors from training samples near each anchor. Speed and quality versus sparse coding.

    **Lab**

    - Implement a tiny ANR on T91 patches and compare it against bicubic on Set5.

??? note "Further reading"

    - **Timofte, De Smet & Van Gool** (ICCV 2013) — [*Anchored neighborhood regression for fast example-based super-resolution*](https://openaccess.thecvf.com/content_iccv_2013/html/Timofte_Anchored_Neighborhood_Regression_2013_ICCV_paper.html)
    - **Timofte, De Smet & Van Gool** (ACCV 2014) — [*A+: Adjusted anchored neighborhood regression for fast super-resolution*](https://doi.org/10.1007/978-3-319-16817-3_8)
    - **Kim & Kwon** (TPAMI 2010) — [*Single-image super-resolution using sparse regression and natural image prior*](https://doi.org/10.1109/TPAMI.2010.25)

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
