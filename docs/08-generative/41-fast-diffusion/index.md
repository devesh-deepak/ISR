---
description: "How do we keep diffusion's realism without paying for tens to hundreds of network evaluations?"
status: planned
---

# Fast diffusion SR: from many steps to one

*How do we keep diffusion's realism without paying for tens to hundreds of network evaluations?*
{ .bb-lead }

**Before this:** [40. Text-to-image priors](../40-t2i-priors/index.md)
{ .bb-prereq }

## Pages in this chapter

<!-- progress:here -->

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.
    **Era:** 2023–2025

    **Learning goals**

    - Why step count dominates cost: latency per step versus total steps.
    - Shortening the chain (residual shifting), inversion, and distillation.
    - Teacher–student distillation: progressive, consistency, adversarial, and score-based (variational and target score distillation).
    - How speed, realism, and fidelity are evaluated together.

??? note "Further reading"

    - **Song et al.** (ICML 2023) — [*Consistency Models*](https://arxiv.org/abs/2303.01469)
    - **Sauer et al.** (ECCV 2024) — [*Adversarial Diffusion Distillation*](https://arxiv.org/abs/2311.17042)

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
