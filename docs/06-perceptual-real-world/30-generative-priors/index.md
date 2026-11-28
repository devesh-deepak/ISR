---
description: "Can a pretrained generator act as the prior that fills in missing detail?"
status: planned
---

# Generative priors before diffusion

*Can a pretrained generator act as the prior that fills in missing detail?*
{ .bb-lead }

**Before this:** [26. Perceptual losses & GANs](../26-perceptual-gans/index.md)
{ .bb-prereq }

## Pages in this chapter

<!-- progress:here -->

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.
    **Era:** 2020–2022

    **Learning goals**

    - Use a pretrained GAN or a vector-quantized codebook as the image prior.
    - Explore the set of HR images that are consistent with one LR input (explorable SR).
    - Bias and identity risks when the prior dominates the evidence.

??? note "Further reading"

    - **Bahat & Michaeli** (CVPR 2020) — [*Explorable Super Resolution*](https://arxiv.org/abs/1912.01839)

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
