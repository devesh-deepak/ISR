---
description: "Can a network keep only part of its features at each step and still be accurate?"
status: planned
---

# Feature distillation: IDN, IMDN, RFDN, and RLFN

*Can a network keep only part of its features at each step and still be accurate?*
{ .bb-lead }

**Before this:** [21.1 CARN](01-carn.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Information distillation: split channels, keep some, and refine the rest (IDN → IMDN).
    - Residual feature distillation (RFDN) and its AIM 2020 win.
    - RLFN: dropping the multi-branch design for runtime, and its NTIRE 2022 win.

??? note "Further reading"

    - **Hui et al.** (CVPR 2018) — [*Fast and Accurate Single Image Super-Resolution via Information Distillation Network*](https://arxiv.org/abs/1803.09454)
    - **Hui et al.** (ACM MM 2019) — [*Lightweight Image Super-Resolution with Information Multi-distillation Network*](https://arxiv.org/abs/1909.11856)
    - **Liu et al.** (ECCVW 2020) — [*Residual Feature Distillation Network for Lightweight Image Super-Resolution*](https://arxiv.org/abs/2009.11551)
    - **Kong et al.** (CVPRW 2022) — [*Residual Local Feature Network for Efficient Super-Resolution*](https://arxiv.org/abs/2205.07514)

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
