---
description: "How can one model upscale by ×1.5, ×3.2, or ×7 without retraining?"
status: planned
---

# Continuous and arbitrary-scale SR

*How can one model upscale by ×1.5, ×3.2, or ×7 without retraining?*
{ .bb-lead }

**Before this:** [16. Where & how to upsample](../../04-cnn-architectures/16-upsampling-layers.md) · [18. Residual & dense backbones](../../04-cnn-architectures/18-residual-dense/index.md)
{ .bb-prereq }

## Pages in this chapter

<!-- progress:here -->

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.
    **Era:** 2019–2025

    **Learning goals**

    - Explain why a fixed ×2 or ×4 head operates on a predetermined output grid.
    - Introduce scale-conditioned upsampling and querying a continuous coordinate-based representation at arbitrary output locations.
    - Local features, relative coordinates, cell size, and the handling of unseen scales.

    **Lab**

    - Query ×1.5, ×2, ×3.2, and ×4 from one model and compare with a fixed-scale method plus a resizing step.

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
