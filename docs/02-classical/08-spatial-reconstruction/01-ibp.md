---
description: "If the estimate doesn't explain the observations, can we push the error back into it?"
status: planned
---

# Iterative back-projection (IBP)

*If the estimate doesn't explain the observations, can we push the error back into it?*
{ .bb-lead }

**Before this:** [8. Spatial-domain reconstruction](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.

    **Learning goals**

    - Explain IBP through a repeatable loop: degrade the current estimate, compare it with the observations, and back-project the residual.
    - The back-projection kernel, convergence, and noise amplification.
    - IBP as gradient descent on the data term, and why it needs a good initialization and a stopping rule.

    **Lab**

    - Implement IBP on the shifted-frames example; plot the residual per iteration with and without noise.

??? note "Further reading"

    - **Irani & Peleg** (CVGIP: Graphical Models and Image Processing 1991) — [*Improving resolution by image registration*](https://www.cse.unr.edu/~bebis/CS791E/FinalPresPapers/ResolutionIrani.pdf)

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
