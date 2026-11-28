---
description: "Can we keep the physical observation model and learn only the prior?"
status: planned
---

# Plug-and-play priors and deep unfolding

*Can we keep the physical observation model and learn only the prior?*
{ .bb-lead }

**Before this:** [29. Other formulations](index.md) · [8.3 MAP estimation & regularization](../../02-classical/08-spatial-reconstruction/03-map-regularization.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Assumptions about natural images (smoothness, sparse edges) written as a prior.

    **Learning goals**

    - Plug-and-play: replace the proximal step of an optimizer with a learned denoiser (IRCNN, DPIR).
    - Deep plug-and-play SR for arbitrary blur kernels (DPSR).
    - Deep unfolding: unroll a fixed number of optimization iterations into a trainable network (USRNet).
    - Connect these to the MAP framework of Chapter 8.

??? note "Further reading"

    - **Zhang et al.** (CVPR 2019) — [*Deep Plug-and-Play Super-Resolution for Arbitrary Blur Kernels*](https://arxiv.org/abs/1903.12529)
    - **Zhang et al.** (TPAMI 2022) — [*Plug-and-Play Image Restoration with Deep Denoiser Prior*](https://arxiv.org/abs/2008.13751)
    - **Zhang et al.** (CVPR 2020) — [*Deep Unfolding Network for Image Super-Resolution*](https://arxiv.org/abs/2003.10428)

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
