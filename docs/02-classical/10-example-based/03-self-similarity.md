---
description: "Can an image super-resolve itself using its own repeated patterns?"
status: planned
---

# Super-resolution from a single image: internal self-similarity

*Can an image super-resolve itself using its own repeated patterns?*
{ .bb-lead }

**Before this:** [10. Example-based SR](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Internal recurrence: similar patches inside the input image itself.

    **Learning goals**

    - Patch recurrence within and across scales: classical and example-based constraints in one framework.
    - Local self-examples for fast image and video upscaling.
    - Transformed self-exemplars for urban scenes with perspective, the paper that introduced Urban100.

    **Lab**

    - Search a downscaled copy of an image for matches to each patch; visualize where good matches exist.

??? note "Further reading"

    - **Glasner, Bagon & Irani** (ICCV 2009) — [*Super-resolution from a single image*](https://pages.cs.wisc.edu/~dyer/cs534/papers/super-resolution2009.pdf)
    - **Freedman & Fattal** (ACM TOG 2011) — [*Image and video upscaling from local self-examples*](https://doi.org/10.1145/1944846.1944852)
    - **Huang, Singh & Ahuja** (CVPR 2015) — [*Single image super-resolution from transformed self-exemplars*](https://openaccess.thecvf.com/content_cvpr_2015/html/Huang_Single_Image_Super-Resolution_2015_CVPR_paper.html)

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
