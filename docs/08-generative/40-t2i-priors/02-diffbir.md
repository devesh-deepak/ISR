---
description: "Should we clean the image first and generate detail second?"
status: planned
---

# DiffBIR: degradation removal, then generation

*Should we clean the image first and generate detail second?*
{ .bb-lead }

**Before this:** [40. Text-to-image priors](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - Two stages: a restoration module removes degradations, then a diffusion module (IRControlNet) generates detail.
    - Region-adaptive restoration guidance to balance quality and fidelity.

??? note "Further reading"

    - **Lin et al.** (ECCV 2024) — [*DiffBIR: Towards Blind Image Restoration with Generative Diffusion Prior*](https://arxiv.org/abs/2308.15070)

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
