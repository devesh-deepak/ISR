---
description: "Can an unconditional diffusion model solve SR without ever being trained for SR?"
status: planned
---

# Training-free diffusion for inverse problems

*Can an unconditional diffusion model solve SR without ever being trained for SR?*
{ .bb-lead }

**Before this:** [37. Diffusion models from scratch](../37-diffusion-basics.md) · [4. The inverse problem & taxonomy](../../01-image-formation/04-inverse-problem.md)
{ .bb-prereq }

## Pages in this chapter

<!-- progress:here -->

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.
    **Era:** 2021–2023

    **Learning goals**

    - Combine a pretrained unconditional prior with the known degradation operator $A$: posterior sampling without SR training.
    - Connect back to the null space (Chapter 4) and to data consistency (Chapter 8).
    - Strengths (any linear operator, no retraining) and weaknesses (known operator required, slow, sensitive to noise).

<!--
WRITING TEMPLATE (invisible on the site; the full template is in templates/page-template.md)
Only pages with `status: done` are published. Set `status: draft` while you write.
The plan box above is an author note: it is never published, so keep it or delete it.

## <What to look for: name the example>

## <Try it: name the action>

??? question "Quick check"

## How it works

## Common pitfalls

**Next →** [Next page](../path.md)
{ .bb-next }
-->
