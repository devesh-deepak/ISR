---
description: "What happens when you scale the prior (SDXL), the data, and the captions?"
status: planned
---

# SUPIR: scaling up restoration

*What happens when you scale the prior (SDXL), the data, and the captions?*
{ .bb-lead }

**Before this:** [40. Text-to-image priors](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - A large adaptor around SDXL, trained on large-scale curated data.
    - Multimodal captions from a vision-language model as prompts; negative prompts for quality.
    - Restoration-guided sampling to limit fidelity drift.

??? note "Further reading"

    - **Yu et al.** (CVPR 2024) — [*Scaling Up to Excellence: Practicing Model Scaling for Photo-Realistic Image Restoration In the Wild*](https://arxiv.org/abs/2401.13627)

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
