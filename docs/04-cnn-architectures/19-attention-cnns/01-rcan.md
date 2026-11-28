---
description: "How do you train a 400-layer SR network, and which channels should it trust?"
status: planned
---

# RCAN: residual channel attention networks

*How do you train a 400-layer SR network, and which channels should it trust?*
{ .bb-lead }

**Before this:** [19. Attention inside CNNs](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Residual-in-residual structure: residual groups with long and short skip connections.
    - Channel attention (squeeze-and-excitation) to reweight feature channels.
    - Why very deep networks help most at ×4 and ×8.

??? note "Further reading"

    - **Zhang et al.** (ECCV 2018) — [*Image super-resolution using very deep residual channel attention networks*](https://www.ecva.net/papers/eccv_2018/papers_ECCV/html/Yulun_Zhang_Image_Super-Resolution_Using_ECCV_2018_paper.php)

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
