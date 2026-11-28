---
description: "How do games render at 1080p and display at 4K with high frame rates?"
status: planned
---

# Real-time upscaling in games and streaming

*How do games render at 1080p and display at 4K with high frame rates?*
{ .bb-lead }

**Before this:** [53. Video SR](53-video/index.md) · [21. Lightweight & mobile SR](../04-cnn-architectures/21-lightweight/index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Neighboring video frames, aligned over time.

    **Learning goals**

    - Spatial upscalers: edge-adaptive upsampling plus sharpening (AMD FSR 1).
    - Temporal upscalers with jittered rendering and motion vectors (NVIDIA DLSS 2 and later, AMD FSR 2 and later, Intel XeSS, Apple MetalFX).
    - Neural supersampling for real-time rendering.
    - Upscaling versus frame generation; super-resolution inside video codecs (AV1) and video players.
    - What differs from photo SR: hard latency budgets, temporal stability, and extra render-time inputs.

??? note "Further reading"

    - **Xiao et al.** (ACM TOG 2020) — [*Neural supersampling for real-time rendering*](https://doi.org/10.1145/3386569.3392376)
    - **AMD** (GPUOpen) — [*FidelityFX Super Resolution 1 (FSR 1)*](https://gpuopen.com/fidelityfx-superresolution/)
    - **NVIDIA** (nvidia.com) — [*DLSS technology overview*](https://www.nvidia.com/en-us/geforce/technologies/dlss/)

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
