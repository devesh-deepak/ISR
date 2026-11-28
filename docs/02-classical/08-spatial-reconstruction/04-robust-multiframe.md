---
description: "What happens when some frames are misaligned or contain outliers?"
status: planned
---

# Robust multi-frame super-resolution

*What happens when some frames are misaligned or contain outliers?*
{ .bb-lead }

**Before this:** [8.3 MAP estimation & regularization](03-map-regularization.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.

    **Learning goals**

    - L1 data terms and the median: robustness to registration errors and moving objects.
    - Shift-and-add as a fast fusion step, followed by deblurring.
    - Bilateral total variation as an edge-preserving prior.

    **Lab**

    - Corrupt one of the shifted frames with a wrong shift; compare L2 and L1 reconstructions.

??? note "Further reading"

    - **Farsiu, Robinson, Elad & Milanfar** (IEEE TIP 2004) — [*Fast and robust multiframe super resolution*](https://pubmed.ncbi.nlm.nih.gov/15462143/)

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
