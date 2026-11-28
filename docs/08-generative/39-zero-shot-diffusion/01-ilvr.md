---
description: "Can we steer each denoising step so that its low frequencies match the reference?"
status: planned
---

# ILVR: iterative latent variable refinement

*Can we steer each denoising step so that its low frequencies match the reference?*
{ .bb-lead }

**Before this:** [39. Training-free diffusion solvers](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - Replace the low-pass content of each intermediate sample with that of the noised LR image.
    - Controlling the strength via the scale of the low-pass filter.

??? note "Further reading"

    - **Choi et al.** (ICCV 2021) — [*ILVR: Conditioning Method for Denoising Diffusion Probabilistic Models*](https://arxiv.org/abs/2108.02938)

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
