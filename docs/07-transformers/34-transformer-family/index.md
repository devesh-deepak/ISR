---
description: "After SwinIR, what did transformer designs change, and what did each change buy?"
status: planned
---

# The SR transformer family tree

*After SwinIR, what did transformer designs change, and what did each change buy?*
{ .bb-lead }

**Before this:** [33. HAT & interpretability](../33-hat-lam/index.md)
{ .bb-prereq }

## Pages in this chapter

<!-- progress:here -->

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.
    **Era:** 2022–2024

    **Learning goals**

    - Design axes: window shape and size, mixing across windows, channel versus spatial attention, token dictionaries, and pretraining.
    - Compare efficient variants through window size, token count, attention placement, tiling, memory, and runtime.

    **Lab**

    - Compare EDSR, SwinIR, and HAT where pretrained models match the same degradation and scale. Inspect repeated structure, boundary artifacts, and end-to-end latency.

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
