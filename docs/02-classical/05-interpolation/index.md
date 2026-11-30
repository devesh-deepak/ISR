---
description: "How far can we get by only spreading the pixels we already have?"
status: planned
---

# Interpolation: the first baseline

*How far can we get by only spreading the pixels we already have?*
{ .bb-lead }

**Before this:** [1. Images as sampled signals](../../01-image-formation/01-images-as-signals.md) · [2. Sampling, aliasing, and blur](../../01-image-formation/02-sampling-aliasing-blur.md)
{ .bb-prereq }

## Pages in this chapter

<!-- progress:here -->

!!! plan "Plan for this page"

    **Where the detail comes from:** Nearby pixels of the same image. Interpolation adds no new information.

    **Learning goals**

    - Interpolation as convolution with a reconstruction kernel, and resizing as resampling on a new grid.
    - Kernel support, separability, coordinate conventions, and boundary handling.
    - Blockiness, smoothing, and ringing: the three failure modes that every kernel trades between.
    - Why every SR paper still reports bicubic: a free, deterministic baseline that needs no training data.

    **Lab**

    - Compute one bilinear pixel by hand, then produce four method outputs (nearest, bilinear, bicubic, Lanczos) from the same LR input.

??? note "Further reading"

    - **Thévenaz, Blu & Unser** (IEEE TMI 2000) — [*Interpolation revisited*](https://doi.org/10.1109/42.875199)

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
