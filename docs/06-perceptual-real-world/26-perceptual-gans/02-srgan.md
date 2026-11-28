---
description: "Can a discriminator teach a generator what real high-frequency detail looks like?"
status: planned
---

# SRGAN: photo-realistic SR with a GAN

*Can a discriminator teach a generator what real high-frequency detail looks like?*
{ .bb-lead }

**Before this:** [26.1 Perceptual & texture losses](01-perceptual-loss.md) · [18.1 SRResNet](../../04-cnn-architectures/18-residual-dense/01-srresnet.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - The SRResNet generator, the discriminator, and the combined VGG and adversarial loss.
    - Mean opinion score (MOS) testing instead of PSNR.
    - Typical artifacts and training instability.

??? note "Further reading"

    - **Ledig et al.** (CVPR 2017) — [*Photo-Realistic Single Image Super-Resolution Using a Generative Adversarial Network*](https://openaccess.thecvf.com/content_cvpr_2017/html/Ledig_Photo-Realistic_Single_Image_CVPR_2017_paper.html)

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
