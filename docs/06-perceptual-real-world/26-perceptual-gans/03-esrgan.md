---
description: "Which architectural and training changes made GAN-based SR sharper and more stable?"
status: planned
---

# ESRGAN: enhanced SRGAN

*Which architectural and training changes made GAN-based SR sharper and more stable?*
{ .bb-lead }

**Before this:** [26.2 SRGAN](02-srgan.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - Residual-in-residual dense blocks (RRDB) without batch normalization.
    - The relativistic discriminator.
    - Perceptual loss on features before activation.
    - Network interpolation to trade fidelity against realism, and the PIRM 2018 win.

??? note "Further reading"

    - **Wang et al.** (ECCVW 2018) — [*ESRGAN: enhanced super-resolution generative adversarial networks*](https://openaccess.thecvf.com/content_eccv_2018_workshops/w25/html/Wang_ESRGAN_Enhanced_Super-Resolution_Generative_Adversarial_Networks_ECCVW_2018_paper.html)
    - **Jolicoeur-Martineau** (ICLR 2019) — [*The relativistic discriminator: a key element missing from standard GAN*](https://arxiv.org/abs/1807.00734)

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
