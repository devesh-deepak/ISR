---
description: "What does a trained network add over bicubic on the same images?"
status: planned
---

# Run your first learned model

*What does a trained network add over bicubic on the same images?*
{ .bb-lead }

**Before this:** [Lesson 3 · Compare upscaling methods with PSNR](03-measure-psnr.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Run one learned model on the cat and zone-plate inputs from Lessons 2–3, with CPU inference and a fixed checkpoint. Explain training only after inference works.
    - If the first model is SRCNN, reuse the bicubic image as its input. Introduce PixelShuffle later, with ESPCN.
    - Compare with bicubic visually and with PSNR, using the reporting habits from Lesson 3, and evaluate on a held-out image.
    - Try one real photo without a reference. Without an aligned original, discuss visible artifacts and whether the new detail looks plausible.
    - When you publish this lesson, rewrite the end of Lesson 3 ("You've finished the available lessons") into a Next block that points here. The home page lists the lesson automatically; add `needs:` (for example "Python and PyTorch") and `time:` (for example "20 min") to the front matter to show them there.

??? note "Further reading"

    - **Dong et al.** (TPAMI 2016) — [*Image Super-Resolution Using Deep Convolutional Networks*](https://arxiv.org/abs/1501.00092)
    - **Shi et al.** (CVPR 2016) — [*Real-Time Single Image and Video Super-Resolution Using an Efficient Sub-Pixel Convolutional Neural Network*](https://arxiv.org/abs/1609.05158)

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
