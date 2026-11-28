---
description: "Can we harvest blur kernels and noise from real photos instead of inventing them?"
status: planned
---

# Learning degradations from real images: kernel estimation and noise injection

*Can we harvest blur kernels and noise from real photos instead of inventing them?*
{ .bb-lead }

**Before this:** [28. Modeling real degradations](index.md) · [27.3 Kernel estimation](../27-blind-sr/03-kernel-estimation.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Estimate kernels from real images and collect noise patches from flat regions.
    - Inject them when building training pairs; the NTIRE 2020 real-world SR challenge win.

??? note "Further reading"

    - **Ji et al.** (CVPRW 2020) — [*Real-world super-resolution via kernel estimation and noise injection*](https://openaccess.thecvf.com/content_CVPRW_2020/html/w31/Ji_Real-World_Super-Resolution_via_Kernel_Estimation_and_Noise_Injection_CVPRW_2020_paper.html)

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
