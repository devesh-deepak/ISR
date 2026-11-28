---
description: "Can one small CNN learn the whole patch-based pipeline end to end?"
status: planned
---

# SRCNN: the bridge from patches to end-to-end learning

*Can one small CNN learn the whole patch-based pipeline end to end?*
{ .bb-lead }

**Before this:** [11. Sparse coding & regression](../02-classical/11-sparse-coding-regression/index.md) · [14. Training an SR model](../03-dl-foundations/14-training.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.
    **Era:** 2014

    **Learning goals**

    - Follow bicubic enlargement, patch-feature extraction, nonlinear feature mapping, and HR reconstruction.
    - Connect each stage to the earlier example-based and sparse-coding pipeline.
    - Training details: T91 sub-images, MSE loss, the Y channel, and why deeper SRCNNs were hard to train at the time.
    - The cost of running learned convolutions on the enlarged grid.

    **Lab**

    - Train a small SRCNN and compare it against bicubic using the same input and metric implementation.

??? note "Further reading"

    - **Dong, Loy, He & Tang** (ECCV 2014) — [*Learning a deep convolutional network for image super-resolution*](https://mlanthology.org/eccv/2014/dong2014eccv-learning/)
    - **Dong, Loy, He & Tang** (TPAMI 2016) — [*Image super-resolution using deep convolutional networks*](https://pubmed.ncbi.nlm.nih.gov/26761735/)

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
