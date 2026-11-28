---
description: "If every patch is a sparse combination of dictionary atoms, can LR and HR patches share the same code?"
status: planned
---

# Super-resolution via sparse representation

*If every patch is a sparse combination of dictionary atoms, can LR and HR patches share the same code?*
{ .bb-lead }

**Before this:** [11. Sparse coding & regression](index.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Where the detail comes from:** External examples: LR–HR pairs learned from a training set.

    **Learning goals**

    - Coupled LR/HR dictionaries trained jointly, and sparse coefficients that transfer between them.
    - Solving for the code (L1 minimization) and enforcing global consistency with back-projection.
    - Zeyde et al.'s faster simplification (K-SVD and OMP), the paper that introduced Set14.
    - The T91 training set and the gradient features that became standard.

??? note "Further reading"

    - **Yang, Wright, Huang & Ma** (IEEE TIP 2010) — [*Image super-resolution via sparse representation*](https://pubmed.ncbi.nlm.nih.gov/20483687/)
    - **Zeyde, Elad & Protter** (Curves and Surfaces 2010) — [*On single image scale-up using sparse-representations*](https://doi.org/10.1007/978-3-642-27413-8_47)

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
