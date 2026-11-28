---
description: "Does super-resolution actually help a downstream task, and if so, how should we train it?"
status: planned
---

# Task-driven SR

*Does super-resolution actually help a downstream task, and if so, how should we train it?*
{ .bb-lead }

**Before this:** [24. A reproducible protocol](../05-evaluation/24-protocol.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Connect SR to downstream OCR, detection, segmentation, or measurement.
    - Is SR helpful for other vision tasks? Evidence from controlled studies.
    - Task-driven losses that backpropagate a detector's loss into the SR network.
    - When to skip pixels entirely and super-resolve features instead.

??? note "Further reading"

    - **Dai et al.** (WACV 2016) — [*Is Image Super-resolution Helpful for Other Vision Tasks?*](https://arxiv.org/abs/1509.07009)
    - **Haris et al.** (arXiv 2018) — [*Task-Driven Super Resolution: Object Detection in Low-resolution Images*](https://arxiv.org/abs/1803.11316)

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
