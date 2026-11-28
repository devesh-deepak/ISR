---
description: "Does diffusing only the residual make diffusion SR easier?"
status: planned
---

# SRDiff: residual diffusion with an LR encoder

*Does diffusing only the residual make diffusion SR easier?*
{ .bb-lead }

**Before this:** [38.1 SR3](01-sr3.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - Predict the residual between the HR image and the upsampled LR image instead of the full image.
    - An LR encoder to condition every denoising step.

??? note "Further reading"

    - **Li et al.** (Neurocomputing 2022) — [*SRDiff: Single Image Super-Resolution with Diffusion Probabilistic Models*](https://arxiv.org/abs/2104.14951)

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
