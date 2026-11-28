---
description: "How do we align a few neighboring frames to the center frame?"
status: planned
---

# Sliding-window VSR: VESPCN, TOFlow, TDAN, and EDVR

*How do we align a few neighboring frames to the center frame?*
{ .bb-lead }

**Before this:** [53. Video SR](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Neighboring video frames, aligned over time.

    **Learning goals**

    - Explicit motion compensation with optical flow (VESPCN) and task-oriented flow (TOFlow).
    - Deformable alignment in feature space (TDAN).
    - Pyramid, cascading, and deformable alignment with temporal–spatial attention (EDVR, NTIRE 2019 winner).

??? note "Further reading"

    - **Caballero et al.** (CVPR 2017) — [*Real-Time Video Super-Resolution with Spatio-Temporal Networks and Motion Compensation*](https://arxiv.org/abs/1611.05250)
    - **Xue et al.** (IJCV 2019) — [*Video Enhancement with Task-Oriented Flow*](https://arxiv.org/abs/1711.09078)
    - **Tian et al.** (CVPR 2020) — [*TDAN: Temporally Deformable Alignment Network for Video Super-Resolution*](https://arxiv.org/abs/1812.02898)
    - **Wang et al.** (CVPRW 2019) — [*EDVR: Video Restoration with Enhanced Deformable Convolutional Networks*](https://arxiv.org/abs/1905.02716)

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
