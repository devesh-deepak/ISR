---
description: "Does large-scale pretraining help low-level vision the way it helps language?"
status: planned
---

# IPT: the pre-trained image processing transformer

*Does large-scale pretraining help low-level vision the way it helps language?*
{ .bb-lead }

**Before this:** [32. IPT & SwinIR](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Pretraining on corrupted ImageNet images for low-level image processing, then task adaptation.
    - Multiple heads and tails around a shared transformer body: a general restoration backbone versus an SR output head.
    - Contrastive learning for generalization, and the data and compute cost.

??? note "Further reading"

    - **Chen et al.** (CVPR 2021) — [*Pre-trained image processing transformer*](https://openaccess.thecvf.com/content/CVPR2021/html/Chen_Pre-Trained_Image_Processing_Transformer_CVPR_2021_paper.html)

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
