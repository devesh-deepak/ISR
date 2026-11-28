---
description: "How do we synthesize training data that looks like the messy images people actually have?"
status: planned
---

# Modeling real-world degradations

*How do we synthesize training data that looks like the messy images people actually have?*
{ .bb-lead }

**Before this:** [27. Blind SR](../27-blind-sr/index.md)
{ .bb-prereq }

## Pages in this chapter

<!-- progress:here -->

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.
    **Era:** 2020–2021

    **Learning goals**

    - Cover blur families, resize kernels, sensor and processed-image noise, JPEG compression, repeated resizing, ringing, and nonlinear camera processing.
    - Explain why the training degradation distribution affects performance on real images: the synthetic-to-real gap.

    **Lab**

    - Design a simple synthetic degradation generator, then compare its outputs with sampled real degraded images. Include ×2, ×4, and compound failure examples.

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
