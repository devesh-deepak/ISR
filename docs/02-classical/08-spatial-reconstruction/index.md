---
description: "How do we turn 'the estimate must explain every observation' into an algorithm?"
status: planned
---

# Spatial-domain reconstruction

*How do we turn 'the estimate must explain every observation' into an algorithm?*
{ .bb-lead }

**Before this:** [4. The inverse problem and types of super-resolution](../../01-image-formation/04-inverse-problem.md) · [7. Multi-frame reconstruction](../07-multiframe-reconstruction.md)
{ .bb-prereq }

## Pages in this chapter

<!-- progress:here -->

!!! plan "Plan for this page"

    **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.
    **Era:** 1989–2009

    **Learning goals**

    - Derive the shared optimization view $\hat{x}=\arg\min_x \left[\lVert Ax-y\rVert^2+\lambda R(x)\right]$ and place every method in this chapter on it.
    - Why spatial-domain methods replaced frequency-domain ones: general motion, spatially varying blur, and easy inclusion of priors.
    - Compare the methods by data term, prior, and optimizer.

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
