---
description: "How can natural hand tremor become a feature instead of a bug?"
status: planned
---

# Handheld multi-frame super-resolution

*How can natural hand tremor become a feature instead of a bug?*
{ .bb-lead }

**Before this:** [52. Burst & multi-frame SR](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.

    **Learning goals**

    - Burst photography pipelines (HDR+) as background.
    - Hand tremor as a source of subpixel shifts, and anisotropic kernel-regression merging directly from RAW.
    - A robustness model for motion and occlusion.

??? note "Further reading"

    - **Hasinoff et al.** (ACM TOG 2016) — [*Burst photography for high dynamic range and low-light imaging on mobile cameras*](https://doi.org/10.1145/2980179.2980254)
    - **Wronski et al.** (ACM TOG 2019) — [*Handheld Multi-Frame Super-Resolution*](https://arxiv.org/abs/1905.03277)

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
