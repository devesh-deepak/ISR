---
description: "How do we handle noisy or nonlinear observations?"
status: planned
---

# Diffusion posterior sampling (DPS)

*How do we handle noisy or nonlinear observations?*
{ .bb-lead }

**Before this:** [39.2 DDRM & DDNM](02-ddrm-ddnm.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - Approximate the likelihood gradient through the denoised estimate.
    - Robustness to measurement noise, and the cost of extra gradient computations.
    - Generative diffusion priors for unknown degradations (GDP).

??? note "Further reading"

    - **Chung et al.** (ICLR 2023) — [*Diffusion Posterior Sampling for General Noisy Inverse Problems*](https://arxiv.org/abs/2209.14687)
    - **Fei et al.** (CVPR 2023) — [*Generative Diffusion Prior for Unified Image Restoration and Enhancement*](https://arxiv.org/abs/2304.01247)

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
