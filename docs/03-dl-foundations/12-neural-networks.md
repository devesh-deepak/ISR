---
description: "What is a neural network, and how does it learn from examples?"
status: planned
---

# Neural networks in one chapter

*What is a neural network, and how does it learn from examples?*
{ .bb-lead }

**Before this:** [6. Measuring quality: PSNR & SSIM](../02-classical/06-first-metrics.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Neurons, linear layers, nonlinearities, and multilayer perceptrons.
    - Loss functions, gradient descent, and stochastic gradient descent.
    - Backpropagation as the chain rule, and autograd in PyTorch.
    - Overfitting and generalization; training, validation, and test sets.
    - PyTorch tensors: shapes (B × C × H × W), dtypes, and devices.

    **Lab**

    - Train a tiny MLP that maps a 3 × 3 LR patch to the HR pixels at its center, a learned interpolator, and compare it with bicubic.

??? note "Further reading"

    - **Goodfellow, Bengio & Courville** (MIT Press 2016) — [*Deep Learning, chapters 6–8*](https://www.deeplearningbook.org/)
    - **Zhang, Lipton, Li & Smola** (online book) — [*Dive into Deep Learning*](https://d2l.ai/)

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
