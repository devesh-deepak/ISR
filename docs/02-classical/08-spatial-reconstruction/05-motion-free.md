---
description: "Can we fuse frames without estimating motion precisely?"
status: planned
---

# Reconstruction without explicit motion: kernel regression and nonlocal means

*Can we fuse frames without estimating motion precisely?*
{ .bb-lead }

**Before this:** [8.4 Robust multi-frame SR](04-robust-multiframe.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.

    **Learning goals**

    - Kernel regression for image reconstruction, and steering kernels that follow local edges.
    - Generalizing nonlocal means to super-resolution: fuse similar patches across frames instead of registering whole frames.
    - These patch-similarity ideas return later in self-similarity SR, non-local attention, and burst SR.

??? note "Further reading"

    - **Takeda, Farsiu & Milanfar** (IEEE TIP 2007) — [*Kernel regression for image processing and reconstruction*](https://doi.org/10.1109/TIP.2006.888330)
    - **Protter, Elad, Takeda & Milanfar** (IEEE TIP 2009) — [*Generalizing the nonlocal-means to super-resolution reconstruction*](https://doi.org/10.1109/TIP.2008.2008067)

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
