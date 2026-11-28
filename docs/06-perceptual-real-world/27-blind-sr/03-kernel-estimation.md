---
description: "Can we recover the blur kernel from the LR image itself?"
status: planned
---

# Estimating the kernel: KernelGAN, IKC, and DAN

*Can we recover the blur kernel from the LR image itself?*
{ .bb-lead }

**Before this:** [27.2 ZSSR](02-zssr.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Internal recurrence: similar patches inside the input image itself.

    **Learning goals**

    - KernelGAN: an internal GAN that finds the downscaling kernel which preserves patch statistics across scales.
    - IKC: iterative kernel correction between an SR network and a kernel predictor.
    - DAN: unfolding the alternating optimization of kernel and image into one network.

??? note "Further reading"

    - **Bell-Kligler et al.** (NeurIPS 2019) — [*Blind Super-Resolution Kernel Estimation using an Internal-GAN*](https://arxiv.org/abs/1909.06581)
    - **Gu et al.** (CVPR 2019) — [*Blind Super-Resolution With Iterative Kernel Correction*](https://arxiv.org/abs/1904.03377)
    - **Luo et al.** (NeurIPS 2020) — [*Unfolding the Alternating Optimization for Blind Super Resolution*](https://arxiv.org/abs/2010.02631)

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
