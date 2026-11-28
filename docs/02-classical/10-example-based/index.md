---
description: "If one image doesn't contain enough information, can other images lend us their details?"
status: planned
---

# Example-based single-image super-resolution

*If one image doesn't contain enough information, can other images lend us their details?*
{ .bb-lead }

**Before this:** [9. Priors & the limits of reconstruction](../09-priors-and-limits.md)
{ .bb-prereq }

## Pages in this chapter

<!-- progress:here -->

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.
    **Era:** 2000–2015

    **Learning goals**

    - Define an image patch and an LR–HR patch pair. Explain patch matching, transferring candidate HR detail, overlapping patches, and combining their estimates.
    - Compare external examples from a training set with internal recurrence of patterns across positions and scales in the input image.
    - Class-specific priors: face hallucination as the first example-based SR (revisited in Chapter 46).

    **Lab**

    - Show when patch recurrence can help with repeated textures and when unfamiliar structures create poor matches.

??? note "Further reading"

    - **Baker & Kanade** (IEEE FG 2000) — [*Hallucinating faces*](https://doi.org/10.1109/AFGR.2000.840616)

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
