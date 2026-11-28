---
description: "What is the simplest way to fill in missing pixels, and what does it cost?"
status: planned
---

# Nearest-neighbor and bilinear interpolation

*What is the simplest way to fill in missing pixels, and what does it cost?*
{ .bb-lead }

**Before this:** [5. Interpolation](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Nearby pixels of the same image. Interpolation adds no new information.

    **Learning goals**

    - A 1D between-sample example: nearest neighbor as a box kernel, linear interpolation as a tent kernel.
    - Bilinear interpolation in 2D as two 1D passes (separability).
    - Compare blockiness (nearest) with blur (bilinear) on 2D edge crops.

    **Lab**

    - Compute one bilinear pixel by hand and check it against your library's output.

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
