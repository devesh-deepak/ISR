---
description: "What changes when the denoiser is a transformer, and how do we give users a fidelity dial?"
status: planned
---

# Diffusion transformers and controllable fidelity

*What changes when the denoiser is a transformer, and how do we give users a fidelity dial?*
{ .bb-lead }

**Before this:** [41. Fewer steps](../41-fast-diffusion/index.md)
{ .bb-prereq }

## Pages in this chapter

<!-- progress:here -->

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.
    **Era:** 2025–2026

    **Learning goals**

    - Diffusion transformers (DiT) and multimodal DiT priors as SR backbones.
    - Introduce semantic conditioning, restoration strength, and data consistency as independent choices.
    - Explain how to log generation settings and compare outputs under controlled conditions.

    **Lab**

    - Generate alternatives with different seeds or strength settings. Compare tiny text and fine lines against the source and a paired reference where available.

??? note "Further reading"

    - **Peebles & Xie** (ICCV 2023) — [*Scalable Diffusion Models with Transformers*](https://arxiv.org/abs/2212.09748)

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
