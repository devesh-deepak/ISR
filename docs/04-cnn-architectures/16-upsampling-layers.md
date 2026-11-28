---
description: "Should a network upsample at the start, at the end, gradually, or back and forth?"
status: planned
---

# Where and how upsampling happens

*Should a network upsample at the start, at the end, gradually, or back and forth?*
{ .bb-lead }

**Before this:** [15. SRCNN](15-srcnn.md) · [5. Interpolation](../02-classical/05-interpolation/index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Compare pre-upsampling, late upsampling, progressive upsampling, and iterative up/down projection, and their cost on the LR versus HR grid.
    - Resize-and-convolve, transposed convolution, learned subpixel convolution (PixelShuffle), and a skip from an upsampled LR input.
    - Draw the PixelShuffle transformation from $Cr^2 \times H \times W$ to $C \times rH \times rW$.
    - Checkerboard and periodic artifacts, ICNR initialization, and boundary effects.

    **Lab**

    - Implement PixelShuffle with reshape and permute and check it against PyTorch. Visualize checkerboard artifacts from a randomly initialized transposed convolution.

??? note "Further reading"

    - **Odena, Dumoulin & Olah** (Distill 2016) — [*Deconvolution and checkerboard artifacts*](https://distill.pub/2016/deconv-checkerboard/)
    - **Aitken et al.** (2017) — [*Checkerboard artifact free sub-pixel convolution: A note on sub-pixel convolution, resize convolution and convolution resize*](https://arxiv.org/abs/1707.02937)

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
