---
description: "Can information propagate across the whole video instead of a short window?"
status: planned
---

# Recurrent VSR: FRVSR, RBPN, BasicVSR, and BasicVSR++

*Can information propagate across the whole video instead of a short window?*
{ .bb-lead }

**Before this:** [53.1 Sliding-window methods](01-sliding-window.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** Neighboring video frames, aligned over time.

    **Learning goals**

    - Frame-recurrent propagation (FRVSR) and recurrent back-projection (RBPN).
    - Use BasicVSR and BasicVSR++ to contrast independent frame processing with propagation across time: bidirectional propagation, flow-guided deformable alignment, and second-order grid propagation.

??? note "Further reading"

    - **Sajjadi et al.** (CVPR 2018) — [*Frame-Recurrent Video Super-Resolution*](https://arxiv.org/abs/1801.04590)
    - **Haris et al.** (CVPR 2019) — [*Recurrent Back-Projection Network for Video Super-Resolution*](https://arxiv.org/abs/1903.10128)
    - **Chan et al.** (CVPR 2021) — [*BasicVSR: The Search for Essential Components in Video Super-Resolution and Beyond*](https://arxiv.org/abs/2012.02181)
    - **Chan et al.** (CVPR 2022) — [*BasicVSR++: improving video super-resolution with enhanced propagation and alignment*](https://openaccess.thecvf.com/content/CVPR2022/html/Chan_BasicVSR_Improving_Video_Super-Resolution_With_Enhanced_Propagation_and_Alignment_CVPR_2022_paper.html)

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
