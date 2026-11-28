---
description: "How does SR change when every pixel is a measurement of the Earth?"
status: planned
---

# Remote-sensing SR

*How does SR change when every pixel is a measurement of the Earth?*
{ .bb-lead }

**Before this:** [7. Multi-frame reconstruction](../02-classical/07-multiframe-reconstruction.md) · [24. A reproducible protocol](../05-evaluation/24-protocol.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Extra measurements: several subpixel-shifted observations of the same scene.

    **Learning goals**

    - Single-image and multi-temporal satellite SR (the PROBA-V challenge and HighRes-net), and the WorldStrat dataset.
    - Pansharpening: fusing a high-resolution panchromatic band with lower-resolution multispectral bands.
    - Hyperspectral SR and sensor-specific modulation transfer functions.
    - Radiometric fidelity: for measurement, compare recovered values against a calibrated or otherwise independent reference.

??? note "Further reading"

    - **Deudon et al.** (arXiv 2020) — [*HighRes-net: Recursive Fusion for Multi-Frame Super-Resolution of Satellite Imagery*](https://arxiv.org/abs/2002.06460)
    - **Cornebise et al.** (NeurIPS 2022 Datasets & Benchmarks) — [*Open High-Resolution Satellite Imagery: The WorldStrat Dataset -- With Application to Super-Resolution*](https://arxiv.org/abs/2207.06418)
    - **Masi, Cozzolino, Verdoliva & Scarpa** (Remote Sensing 2016) — [*Pansharpening by convolutional neural networks*](https://doi.org/10.3390/rs8070594)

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
