---
description: "Can a pretrained Stable Diffusion start from the LR latent and finish in one step?"
status: planned
---

# OSEDiff: one-step effective diffusion

*Can a pretrained Stable Diffusion start from the LR latent and finish in one step?*
{ .bb-lead }

**Before this:** [41. Fewer steps](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - Start from the LR image's latent instead of random noise.
    - LoRA fine-tuning with variational score distillation as a regularizer.
    - Speed and quality compared with multi-step methods.

??? note "Further reading"

    - **Wu et al.** (NeurIPS 2024) — [*One-step effective diffusion network for real-world image super-resolution*](https://papers.nips.cc/paper_files/paper/2024/hash/a8223b0ad64007423ffb308b0dd92298-Abstract-Conference.html)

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
