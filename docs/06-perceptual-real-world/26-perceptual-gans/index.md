---
description: "Can we train a network to produce detail that looks real, even when it is not exactly the ground truth?"
status: planned
---

# Perceptual losses and GANs

*Can we train a network to produce detail that looks real, even when it is not exactly the ground truth?*
{ .bb-lead }

**Before this:** [25. Why PSNR-optimal looks blurry](../25-perception-distortion.md)
{ .bb-prereq }

## Pages in this chapter

<!-- progress:here -->

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.
    **Era:** 2016–2022

    **Learning goals**

    - Feature-space (perceptual) losses and adversarial losses: what each one pushes the generator toward.
    - Explain the generator and discriminator, adversarial training basics, and instabilities.
    - Network interpolation: blending a PSNR-oriented and a GAN-trained model.

    **Lab**

    - Compare a fidelity-oriented CNN and a GAN-based model on the same brick, hair, and printed-text crops. Mark details corresponding to the reference and plausible additions.

??? note "Further reading"

    - **Goodfellow et al.** (NeurIPS 2014) — [*Generative Adversarial Networks*](https://arxiv.org/abs/1406.2661)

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
