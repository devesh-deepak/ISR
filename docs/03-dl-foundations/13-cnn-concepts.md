---
description: "Which convolutional building blocks appear in every SR network, and why?"
status: planned
---

# The CNN concepts that SR uses

*Which convolutional building blocks appear in every SR network, and why?*
{ .bb-lead }

**Before this:** [12. Neural networks in one chapter](12-neural-networks.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Convolution as a learned spatial filter, feature maps, channels, activation functions (ReLU, PReLU, LeakyReLU, GELU), stride, padding, and receptive field.
    - Parameter counts and FLOPs or MACs. The difference between theoretical and effective receptive field.
    - Skip connections and residual learning.
    - Normalization layers, and why many SR networks remove batch normalization.
    - Padding modes and border artifacts.

    **Lab**

    - Trace the tensor shapes of a small SR network on a single image patch. Count its parameters and MACs by hand, then check with a profiler.

??? note "Further reading"

    - **Dumoulin & Visin** (2016) — [*A guide to convolution arithmetic for deep learning*](https://arxiv.org/abs/1603.07285)
    - **He et al.** (CVPR 2016) — [*Deep Residual Learning for Image Recognition*](https://arxiv.org/abs/1512.03385)
    - **Luo et al.** (NeurIPS 2016) — [*Understanding the Effective Receptive Field in Deep Convolutional Neural Networks*](https://arxiv.org/abs/1701.04128)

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
