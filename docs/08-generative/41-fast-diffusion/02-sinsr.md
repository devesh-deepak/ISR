---
description: "Can a deterministic mapping distilled from ResShift do the job in one step?"
status: planned
---

# SinSR: single-step diffusion SR

*Can a deterministic mapping distilled from ResShift do the job in one step?*
{ .bb-lead }

**Before this:** [41.1 ResShift](01-resshift.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - Derive a deterministic sampling path, then distill it into one step.
    - A consistency-preserving loss that uses the ground truth.

??? note "Further reading"

    - **Wang et al.** (CVPR 2024) — [*SinSR: diffusion-based image super-resolution in a single step*](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_SinSR_Diffusion-Based_Image_Super-Resolution_in_a_Single_Step_CVPR_2024_paper.html)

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
