---
description: "If the operator is linear, can we decompose it and generate only what it hides?"
status: planned
---

# DDRM and DDNM: spectral and null-space solvers

*If the operator is linear, can we decompose it and generate only what it hides?*
{ .bb-lead }

**Before this:** [39. Training-free diffusion solvers](index.md) · [4. The inverse problem and types of super-resolution](../../01-image-formation/04-inverse-problem.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - DDRM: run diffusion in the SVD domain of the degradation operator.
    - DDNM: range–null space decomposition. Keep the range-space part fixed by the LR image and let diffusion fill the null space.

??? note "Further reading"

    - **Kawar et al.** (NeurIPS 2022) — [*Denoising Diffusion Restoration Models*](https://arxiv.org/abs/2201.11793)
    - **Wang et al.** (ICLR 2023) — [*Zero-Shot Image Restoration Using Denoising Diffusion Null-Space Model*](https://arxiv.org/abs/2212.00490)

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
