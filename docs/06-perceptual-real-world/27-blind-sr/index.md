---
description: "What if we don't know the blur kernel or the noise that produced the LR image?"
status: planned
---

# Blind SR: estimating or adapting to the degradation

*What if we don't know the blur kernel or the noise that produced the LR image?*
{ .bb-lead }

**Before this:** [3. The forward degradation model](../../01-image-formation/03-degradation-model.md) · [18. Residual & dense backbones](../../04-cnn-architectures/18-residual-dense/index.md)
{ .bb-prereq }

## Pages in this chapter

<!-- progress:here -->

!!! plan "Plan for this page"

    **Era:** 2018–2022

    **Learning goals**

    - Contrast supplying an estimated kernel or degradation condition to a network with training over many degradations and adapting to each test image.
    - Why a bicubic-trained model fails on a slightly different blur (degradation mismatch).

    **Lab**

    - Degrade a test image with unseen blur, then compare a bicubic-trained model, a degradation-conditioned model, and a self-adapting approach where feasible.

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
