---
description: "Can several slightly shifted low-resolution photos contain more detail than any one of them?"
status: planned
---

# The first super-resolution: multi-frame reconstruction

*Can several slightly shifted low-resolution photos contain more detail than any one of them?*
{ .bb-lead }

**Before this:** [3. The degradation model](../01-image-formation/03-degradation-model.md) · [4. The inverse problem and types of super-resolution](../01-image-formation/04-inverse-problem.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.
    **Era:** 1984–1990s

    **Learning goals**

    - Start with the often-cited 1984 work of Tsai and Huang on multi-frame reconstruction using the Fourier domain.
    - Subpixel shifts and complementary samples. Identical frames help average independent noise, while suitably shifted observations may add spatial information.
    - Follow registration → mapping to a common grid → fusion → reconstruction. Aliasing relationships, registration accuracy, and the assumptions behind frequency-domain reconstruction (global translation, shift-invariant blur).
    - Image registration basics: phase correlation and Lucas–Kanade with subpixel accuracy.
    - Noise and blur in the frequency domain (Kim, Bose & Valenzuela 1990), and why spatial-domain methods took over.

    **Lab**

    - Generate complementary samples from a small HR grid, recover the grid from several shifted frames, then repeat with an alignment error.

??? note "Further reading"

    - **Tsai & Huang** (Advances in Computer Vision and Image Processing 1984) — [*Multiframe image restoration and registration (bibliographic record)*](https://cir.nii.ac.jp/crid/1570291226289224960?lang=en)
    - **Park, Park & Kang** (IEEE Signal Processing Magazine 2003) — [*Super-Resolution Image Reconstruction: A Technical Overview*](https://ieeexplore.ieee.org/document/1203207)
    - **Kim, Bose & Valenzuela** (IEEE TASSP 1990) — [*Recursive reconstruction of high resolution image from noisy undersampled multiframes*](https://doi.org/10.1109/29.56062)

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
