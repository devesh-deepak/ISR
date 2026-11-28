---
description: "Can the network search the whole image for similar patches, as Glasner et al. did by hand?"
status: planned
---

# Non-local and cross-scale attention

*Can the network search the whole image for similar patches, as Glasner et al. did by hand?*
{ .bb-lead }

**Before this:** [19. Attention inside CNNs](index.md) · [10.3 Internal self-similarity](../../02-classical/10-example-based/03-self-similarity.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Internal recurrence: similar patches inside the input image itself.

    **Learning goals**

    - Non-local operations: every position attends to every other position.
    - Cross-scale non-local attention as learned internal patch recurrence.
    - Non-local sparse attention: hashing to make it affordable.
    - This chapter is the bridge to the transformers of Part VII.

??? note "Further reading"

    - **Mei et al.** (CVPR 2020) — [*Image Super-Resolution with Cross-Scale Non-Local Attention and Exhaustive Self-Exemplars Mining*](https://arxiv.org/abs/2006.01424)
    - **Mei, Fan & Zhou** (CVPR 2021) — [*Image super-resolution with non-local sparse attention*](https://openaccess.thecvf.com/content/CVPR2021/html/Mei_Image_Super-Resolution_With_Non-Local_Sparse_Attention_CVPR_2021_paper.html)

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
