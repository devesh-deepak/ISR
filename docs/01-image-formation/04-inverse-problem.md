---
description: "Learn why many HR images fit the same LR image, how an image prior helps choose among them, and how the types of super-resolution differ."
status: planned
---

# The inverse problem and types of super-resolution

*If many HR images fit the same LR image, which one should a method return?*
{ .bb-lead }

**Before this:** [3. The degradation model](03-degradation-model.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Ill-posedness (existence, uniqueness, stability), underdetermination, and identifiability.
    - The null space of the degradation operator. Every HR estimate is a part fixed by the LR image plus a part the LR image cannot see; super-resolution is about filling in the second part.
    - Reconstruction error, data consistency, and an image prior. Treat the degradation operator and the prior as separate modeling choices.
    - The Bayesian view: posterior ∝ likelihood × prior. There are three ways to answer: the posterior mean (MMSE, safe but blurry), the posterior mode (MAP), and a posterior sample (sharp but possibly invented). This explains why PSNR-trained CNNs, GANs, and diffusion models behave so differently.
    - Single-image SR (SISR), multi-image or burst SR, and video SR. Reference-based SR (RefSR) is a separate setting with an extra exemplar.
    - Known-degradation (non-blind) SR, blind SR, and real-world SR. Fixed integer scale versus arbitrary scale. Paired versus unpaired training data.
    - Set expectations for ambiguity. Downsampling agreement is a useful check, and distinct HR candidates can still satisfy it.

    **Lab**

    - Take one LR image and construct three different HR images that all downsample back to it exactly by adding null-space components. Verify numerically, then compare them visually.

??? note "Further reading"

    - **Bertero & Boccacci** (1998) — *Introduction to Inverse Problems in Imaging, chapter 1*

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
