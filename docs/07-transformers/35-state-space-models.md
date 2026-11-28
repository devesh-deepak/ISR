---
description: "Can a linear-time sequence model replace attention for restoration?"
status: planned
---

# State-space models: MambaIR and beyond

*Can a linear-time sequence model replace attention for restoration?*
{ .bb-lead }

**Before this:** [31. Attention from first principles](31-attention-basics.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.
    **Era:** 2024–2025

    **Learning goals**

    - State-space models in brief: from S4 to Mamba's selective scan with linear complexity.
    - Use MambaIR and MambaIRv2 to introduce the scan order of spatial features and alternate ways to model long-range dependencies.
    - The causality problem of 1D scans over 2D images, and MambaIRv2's attentive state space.
    - Compare with windowed attention in accuracy, memory, and runtime.

??? note "Further reading"

    - **Gu & Dao** (COLM 2024) — [*Mamba: Linear-Time Sequence Modeling with Selective State Spaces*](https://arxiv.org/abs/2312.00752)
    - **Guo et al.** (ECCV 2024) — [*MambaIR: A Simple Baseline for Image Restoration with State-Space Model*](https://arxiv.org/abs/2402.15648)
    - **Guo et al.** (CVPR 2025) — [*MambaIRv2: attentive state space restoration*](https://openaccess.thecvf.com/content/CVPR2025/html/Guo_MambaIRv2_Attentive_State_Space_Restoration_CVPR_2025_paper.html)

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
