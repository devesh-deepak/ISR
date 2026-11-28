---
description: "Can recognizing what is in the image help restore it?"
status: planned
---

# Semantic guidance: PASD and SeeSR

*Can recognizing what is in the image help restore it?*
{ .bb-lead }

**Before this:** [40. Text-to-image priors](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** A learned generative prior that samples plausible detail, which may not match the true scene.

    **Learning goals**

    - Pixel-aware cross-attention and high-level information extraction (PASD).
    - Degradation-aware prompt extraction with tag-style prompts (SeeSR).
    - When semantic guidance helps, and when it invents the wrong content.

??? note "Further reading"

    - **Yang et al.** (ECCV 2024) — [*Pixel-Aware Stable Diffusion for Realistic Image Super-resolution and Personalized Stylization*](https://arxiv.org/abs/2308.14469)
    - **Wu et al.** (CVPR 2024) — [*SeeSR: Towards Semantics-Aware Real-World Image Super-Resolution*](https://arxiv.org/abs/2311.16518)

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
