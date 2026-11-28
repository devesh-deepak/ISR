---
description: "Can you compare four eras of SR honestly, on the same images, with one protocol?"
status: planned
---

# A reproducible capstone

*Can you compare four eras of SR honestly, on the same images, with one protocol?*
{ .bb-lead }

**Before this:** [24. A reproducible protocol](../05-evaluation/24-protocol.md) · [28. Modeling real degradations](../06-perceptual-real-world/28-real-degradations/index.md) · [32. IPT & SwinIR](../07-transformers/32-ipt-swinir/index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Compare bicubic, a trained SRCNN or EDSR-style CNN, a pretrained transformer such as SwinIR, and a blind real-world model such as Real-ESRGAN. Add one pretrained diffusion model for the advanced version.
    - Use two evaluation tracks. For controlled synthetic ×4 images, report paired fidelity with one common protocol and compare models whose training assumptions match the track. For real degraded images, inspect crops, collect suitable perceptual or human assessments, and use paired scores only where aligned references exist.
    - Produce a results table, linked-zoom comparisons, a runtime and memory table, and three explained failure cases. Publish configuration, dataset provenance, seeds, checkpoints, and execution steps.
    - Write the final discussion around three questions. Where did each method improve reconstruction? Which details had independent evidence? What did each improvement cost in time and memory?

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
