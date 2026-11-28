---
description: "Instead of one answer, can a model give us the whole distribution of plausible HR images?"
status: planned
---

# SR as sampling: normalizing flows and diverse SR

*Instead of one answer, can a model give us the whole distribution of plausible HR images?*
{ .bb-lead }

**Before this:** [25. Why PSNR-optimal looks blurry](../06-perceptual-real-world/25-perception-distortion.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.
    **Era:** 2020–2021

    **Learning goals**

    - Use SRFlow to show another way to sample candidate HR images conditioned on one LR input. Compare with point estimates and diffusion sampling.
    - Invertible networks, exact likelihood, and sampling temperature.
    - Hierarchical conditional flows (HCFlow), and the NTIRE 2021 'Learning the super-resolution space' challenge: diversity versus consistency with the input.

??? note "Further reading"

    - **Lugmayr et al.** (ECCV 2020) — [*SRFlow: Learning the Super-Resolution Space with Normalizing Flow*](https://arxiv.org/abs/2006.14200)
    - **Liang et al.** (ICCV 2021) — [*Hierarchical Conditional Flow: A Unified Framework for Image Super-Resolution and Image Rescaling*](https://arxiv.org/abs/2108.05301)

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
