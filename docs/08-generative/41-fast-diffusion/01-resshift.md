---
description: "What if the chain started from the LR image instead of pure noise?"
status: planned
---

# ResShift: diffusion by residual shifting

*What if the chain started from the LR image instead of pure noise?*
{ .bb-lead }

**Before this:** [41. Fewer steps](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - Use ResShift to explain a shorter process shaped by the LR–HR residual (about 15 steps).
    - A flexible noise schedule that trades fidelity against realism.

??? note "Further reading"

    - **Yue, Wang & Loy** (NeurIPS 2023) — [*ResShift: efficient diffusion model for image super-resolution by residual shifting*](https://proceedings.neurips.cc/paper_files/paper/2023/hash/2ac2eac5098dba08208807b65c5851cc-Abstract-Conference.html)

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
