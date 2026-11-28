---
description: "Who these notes are for, how they are organized, and how every page is built."
---

# How to use these notes

These notes teach image super-resolution (SR) from first principles to the research frontier: from sampling theory and
bicubic interpolation, through classical reconstruction, sparse coding, and CNNs, to transformers and diffusion models.
They are written one page at a time. Pages that are still **planned** already show their learning goals and primary
readings, so the whole map is visible from day one.

## Who this is for

- Students and engineers who know some Python and want a complete, honest picture of SR.
- Readers new to deep learning: [Part III](../03-dl-foundations/index.md) teaches what you need.
- Researchers who want a map of the field and a reproducible evaluation habit.

**You need:** basic Python and NumPy, school-level calculus, and a little linear algebra (vectors and matrices). Fourier
analysis, probability, CNNs, attention, and diffusion are introduced when they are first needed, and the
[math refresher](../appendix/math-refresher.md) collects them for reference.

## How the notes are organized

| Tab | Parts | What you will learn |
| --- | --- | --- |
| Start Here | 0 | The problem, a short history, and your toolkit |
| Foundations | I–II | How images form, why SR is ill-posed, and every classical method |
| Deep Learning | III–V | How networks learn SR, the CNN era, and fair evaluation |
| Modern SR | VI–VIII | Perceptual and real-world SR, transformers, and diffusion |
| Beyond | IX–XI | Arbitrary scales, specific domains, burst and video, deployment, ethics, and a capstone |
| Reference | Appendices | Math, notation, glossary, reading list, and resources |

The teaching order is not the historical order. Multi-frame reconstruction, where SR began, comes early because it makes
the value of extra measurements concrete; burst and video SR return in Part X once the single-image ideas are in place.
See the [short history](02-history.md) and the [roadmap](roadmap.md).

## The question behind every page

> **Where does the new detail come from?**

Interpolation spreads the pixels you already have. Multi-frame methods add real measurements. Priors encode assumptions
about natural images. Example-based and learned methods borrow detail from training data or from the image itself.
Generative models sample plausible detail that may not be true. Every page names its source of detail in the *At a glance* box.

## Anatomy of a page

1. **Guiding question and prerequisites**: what the page answers and what it builds on.
2. **The idea in plain language**: before any equation.
3. **How it works**: inputs, outputs, assumptions, and processing flow, with equations or tensor shapes.
4. **Worked example and minimal code**: small enough to run on a laptop.
5. **Lab**: a fixed input with expected observations, followed by successes and failure cases.
6. **Quick check and primary reading**: a short self-test and one or two papers to read next.

## Status markers

Pages carry one of three states, shown in the navigation and on the [progress page](progress.md):
:material-circle-outline:{ .status-icon .status-icon--planned } planned ·
:material-progress-pencil:{ .status-icon .status-icon--draft } draft ·
:material-check-circle:{ .status-icon .status-icon--done } complete.

## Conventions

- $x$ is the unknown HR image, $y$ the observed LR image, $\hat{x}$ an estimate, and $s$ the scale factor. The full list is on the [notation](../appendix/notation.md) page.
- Tensors are $B \times C \times H \times W$, and images are floats in $[0, 1]$ unless stated otherwise.
- Dotted abbreviations show their definition when you hover over them; the [glossary](../appendix/glossary.md) has the rest.
