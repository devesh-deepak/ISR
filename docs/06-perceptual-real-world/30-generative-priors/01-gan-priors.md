---
description: "Can we search a GAN's latent space for an HR image that downsamples to our input?"
status: planned
---

# GAN priors: PULSE and GLEAN

*Can we search a GAN's latent space for an HR image that downsamples to our input?*
{ .bb-lead }

**Before this:** [30. Generative priors before diffusion](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - PULSE: latent-space search in StyleGAN for downscaling-consistent faces.
    - The 2020 bias controversy: what PULSE's outputs revealed about dataset and prior bias.
    - GLEAN: a generative latent bank that feeds StyleGAN features into an encoder–decoder.

??? note "Further reading"

    - **Menon et al.** (CVPR 2020) — [*PULSE: Self-Supervised Photo Upsampling via Latent Space Exploration of Generative Models*](https://arxiv.org/abs/2003.03808)
    - **Chan et al.** (CVPR 2021) — [*GLEAN: Generative Latent Bank for Large-Factor Image Super-Resolution*](https://arxiv.org/abs/2012.00739)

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
