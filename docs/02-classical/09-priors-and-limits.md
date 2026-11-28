---
description: "How far can reconstruction go on its own, and why did the field turn to learning?"
status: planned
---

# Image priors and the limits of reconstruction

*How far can reconstruction go on its own, and why did the field turn to learning?*
{ .bb-lead }

**Before this:** [8. Spatial-domain reconstruction](08-spatial-reconstruction/index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Assumptions about natural images (smoothness, sparse edges) written as a prior.

    **Learning goals**

    - Compare smoothness, edge-preserving total variation (TV), and robust priors. Introduce the role of the regularization weight.
    - Single-image edge priors: the gradient profile prior and imposed edge statistics.
    - Baker and Kanade: as magnification grows, reconstruction constraints carry less and less information. 'Hallucination' from recognition-based priors.
    - Lin and Shum: fundamental limits of reconstruction-based SR under local translation.
    - The conclusion that motivates the rest of Part II: large magnifications need priors learned from data.

    **Lab**

    - Run your MAP solver at ×2, ×4, and ×8 on the shifted-frames example and plot the error against scale.

??? note "Further reading"

    - **Baker & Kanade** (TPAMI 2002) — [*Limits on super-resolution and how to break them*](https://doi.org/10.1109/TPAMI.2002.1033210)
    - **Lin & Shum** (TPAMI 2004) — [*Fundamental limits of reconstruction-based superresolution algorithms under local translation*](https://doi.org/10.1109/TPAMI.2004.1261081)
    - **Sun, Xu & Shum** (CVPR 2008) — [*Image super-resolution using gradient profile prior*](https://doi.org/10.1109/CVPR.2008.4587659)
    - **Fattal** (ACM TOG (SIGGRAPH) 2007) — [*Image upsampling via imposed edge statistics*](https://doi.org/10.1145/1276377.1276496)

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
