---
description: "Can we describe the answer as 'anything that satisfies all these constraints'?"
status: planned
---

# Projection onto convex sets (POCS)

*Can we describe the answer as 'anything that satisfies all these constraints'?*
{ .bb-lead }

**Before this:** [8. Spatial-domain reconstruction](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.

    **Learning goals**

    - Constraint sets: data consistency per observation, amplitude bounds, and smoothness.
    - Alternating projections, and why convexity guarantees convergence to a point in the intersection when it is non-empty.
    - Strengths (constraints are easy to add) and weaknesses (no unique solution, slow convergence).

??? note "Further reading"

    - **Stark & Oskoui** (JOSA A 1989) — [*High-resolution image recovery from image-plane arrays, using convex projections*](https://doi.org/10.1364/JOSAA.6.001715)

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
