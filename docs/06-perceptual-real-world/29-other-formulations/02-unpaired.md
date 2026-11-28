---
description: "Can we learn SR from LR photos and unrelated HR photos?"
status: planned
---

# Unpaired and unsupervised real-world SR

*Can we learn SR from LR photos and unrelated HR photos?*
{ .bb-lead }

**Before this:** [29. Other formulations](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Learn the degradation first with a GAN, then train SR on the generated pairs.
    - Cycle consistency: CinCGAN.
    - Frequency separation for real-world SR, and unsupervised learning of the degradation.

??? note "Further reading"

    - **Bulat et al.** (ECCV 2018) — [*To learn image super-resolution, use a GAN to learn how to do image degradation first*](https://arxiv.org/abs/1807.11458)
    - **Yuan et al.** (CVPRW 2018) — [*Unsupervised Image Super-Resolution using Cycle-in-Cycle Generative Adversarial Networks*](https://arxiv.org/abs/1809.00437)
    - **Fritsche et al.** (ICCVW 2019) — [*Frequency Separation for Real-World Super-Resolution*](https://arxiv.org/abs/1911.07850)
    - **Lugmayr et al.** (ICCVW 2019) — [*Unsupervised Learning for Real-World Super-Resolution*](https://arxiv.org/abs/1909.09629)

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
