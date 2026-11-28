---
description: "How do modern phones turn a handheld burst into one sharper photo?"
status: planned
---

# Burst and multi-frame image SR

*How do modern phones turn a handheld burst into one sharper photo?*
{ .bb-lead }

**Before this:** [7. Multi-frame reconstruction](../../02-classical/07-multiframe-reconstruction.md) · [8. Spatial-domain reconstruction](../../02-classical/08-spatial-reconstruction/index.md)
{ .bb-prereq }

## Pages in this chapter

<!-- progress:here -->

!!! plan "Plan for this page"

    **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.
    **Era:** 2016–2023

    **Learning goals**

    - Return to the 1984 problem with modern learned alignment and feature fusion.
    - Cover reference-frame selection, optical flow or deformable alignment, occlusion, confidence weighting, and sensor noise.
    - Compare RGB bursts and RAW bursts. Introduce demosaicing, Bayer sampling, and the order of processing stages.

    **Lab**

    - Compare the single best frame with registered fusion on the same synthetic sequence. Add motion and exposure changes, then inspect alignment failures and ghosting.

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
