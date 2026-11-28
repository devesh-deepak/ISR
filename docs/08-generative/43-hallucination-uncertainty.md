---
description: "When a generative model adds detail, how do we know whether it is evidence or invention?"
status: planned
---

# Evaluating generative SR: hallucination and uncertainty

*When a generative model adds detail, how do we know whether it is evidence or invention?*
{ .bb-lead }

**Before this:** [25. Why PSNR-optimal looks blurry](../06-perceptual-real-world/25-perception-distortion.md) · [39. Training-free diffusion solvers](39-zero-shot-diffusion/index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Data-consistency checks: downsample the output and compare it with the input.
    - Seed-variance maps as a cheap uncertainty estimate, and distribution-free uncertainty intervals.
    - Hallucination scores and human studies for generative SR.
    - Report generation settings (seed, steps, guidance, strength) so that results are reproducible.

    **Lab**

    - Run a diffusion SR model with ten seeds; build a per-pixel variance map and compare it with the error map against the HR image.

??? note "Further reading"

    - **Ren et al.** (arXiv 2025) — [*Hallucination Score: Towards Mitigating Hallucinations in Generative Image Super-Resolution*](https://arxiv.org/abs/2507.14367)
    - **Angelopoulos et al.** (ICML 2022) — [*Image-to-Image Regression with Distribution-Free Uncertainty Quantification and Applications in Imaging*](https://arxiv.org/abs/2202.05265)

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
