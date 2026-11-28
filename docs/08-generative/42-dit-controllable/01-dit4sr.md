---
description: "How do we inject LR information into a multimodal diffusion transformer?"
status: planned
---

# DiT4SR: taming a diffusion transformer

*How do we inject LR information into a multimodal diffusion transformer?*
{ .bb-lead }

**Before this:** [42. Diffusion transformers & control](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - Feeding LR tokens into the joint attention of a pretrained diffusion transformer.
    - Cross-stream convolutions to strengthen local information.

??? note "Further reading"

    - **Duan et al.** (ICCV 2025) — [*DiT4SR: Taming Diffusion Transformer for Real-World Image Super-Resolution*](https://arxiv.org/abs/2503.23580)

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
