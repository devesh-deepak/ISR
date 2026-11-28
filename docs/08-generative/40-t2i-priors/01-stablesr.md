---
description: "How do you make Stable Diffusion respect an LR input without retraining it?"
status: planned
---

# StableSR: exploiting a diffusion prior

*How do you make Stable Diffusion respect an LR input without retraining it?*
{ .bb-lead }

**Before this:** [40. Text-to-image priors](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - Use StableSR to illustrate a pretrained diffusion prior adapted to restoration: a time-aware encoder injects LR features into a frozen model.
    - Controllable feature wrapping to trade fidelity against realism.
    - Progressive aggregation sampling for arbitrary-size images.

??? note "Further reading"

    - **Wang, Yue, Zhou, Chan & Loy** (IJCV 2024) — [*Exploiting diffusion prior for real-world image super-resolution*](https://doi.org/10.1007/S11263-024-02168-7)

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
