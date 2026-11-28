---
description: "Can we train a rich multi-branch block and deploy it as a single convolution?"
status: planned
---

# Structural re-parameterization for mobile SR

*Can we train a rich multi-branch block and deploy it as a single convolution?*
{ .bb-lead }

**Before this:** [21. Lightweight & mobile SR](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Merging parallel linear branches into one kernel after training.
    - The edge-oriented convolution block (ECBSR) for real-time mobile SR.
    - Quantization-friendliness and the Mobile AI challenges.

??? note "Further reading"

    - **Zhang, Zeng & Zhang** (ACM MM 2021) — [*Edge-oriented convolution block for real-time super resolution on mobile devices*](https://doi.org/10.1145/3474085.3475291)
    - **Ignatov et al.** (CVPRW 2021) — [*Real-Time Quantized Image Super-Resolution on Mobile NPUs, Mobile AI 2021 Challenge: Report*](https://arxiv.org/abs/2105.07825)

<!--
WRITING TEMPLATE (invisible on the site; the full template is in templates/page-template.md)
Only pages with `status: done` are published. Set `status: draft` while you write.
The plan box above is an author note: it is never published, so keep it or delete it.

## <What to look for: name the example>

## <Try it: name the action>

??? question "Quick check"

## How it works

## Common pitfalls

**Next →** [Next page](../path.md)
{ .bb-next }
-->
