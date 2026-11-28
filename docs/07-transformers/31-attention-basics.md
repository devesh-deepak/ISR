---
description: "What is self-attention, and how do we make it work on images with millions of pixels?"
status: planned
---

# Attention from image patches up

*What is self-attention, and how do we make it work on images with millions of pixels?*
{ .bb-lead }

**Before this:** [19. Attention inside CNNs](../04-cnn-architectures/19-attention-cnns/index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Teach tokens, queries, keys, values, self-attention, multi-head attention, position information, layer normalization, and residual blocks.
    - Connect image features to tokens and reconstructed pixels. Restoration designs keep full spatial resolution instead of coarse patch tokens.
    - Compare global attention with windowed attention: long-range interactions versus quadratic cost on large images.
    - The Vision Transformer and Swin Transformer as general backbones; relative position bias.

    **Lab**

    - Implement single-head self-attention on a 16 × 16 feature map, then count FLOPs for global attention versus 8 × 8 windows at 256 × 256.

??? note "Further reading"

    - **Vaswani et al.** (NeurIPS 2017) — [*Attention Is All You Need*](https://arxiv.org/abs/1706.03762)
    - **Dosovitskiy et al.** (ICLR 2021) — [*An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale*](https://arxiv.org/abs/2010.11929)
    - **Liu et al.** (ICCV 2021) — [*Swin Transformer: Hierarchical Vision Transformer using Shifted Windows*](https://arxiv.org/abs/2103.14030)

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
