---
description: "When the goal is reading rather than looking, what should SR optimize?"
status: planned
---

# Text and document SR

*When the goal is reading rather than looking, what should SR optimize?*
{ .bb-lead }

**Before this:** [24. A reproducible protocol](../05-evaluation/24-protocol.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Scene-text SR with real LR–HR pairs (TextZoom, TSRN) and text-aware attention (TATT).
    - Document scans: stroke width, binarization, and the resolution OCR needs.
    - Connect SR to downstream OCR. For text, include character error rate (CER).
    - The special danger of hallucinated characters: a plausible wrong digit is worse than a blurry one.

??? note "Further reading"

    - **Wang et al.** (ECCV 2020) — [*Scene Text Image Super-Resolution in the Wild*](https://arxiv.org/abs/2005.03341)
    - **Ma et al.** (CVPR 2022) — [*A Text Attention Network for Spatial Deformation Robust Scene Text Image Super-resolution*](https://arxiv.org/abs/2203.09388)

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
