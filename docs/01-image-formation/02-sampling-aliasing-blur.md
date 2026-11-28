---
description: "Why do fine patterns turn into moiré, and what happens to a scene before it ever becomes pixels?"
status: planned
---

# Sampling, aliasing, and optical blur

**Guiding question.** Why do fine patterns turn into moiré, and what happens to a scene before it ever becomes pixels?
{ .guiding-question }

!!! abstract "At a glance"

    - **Builds on:** [1. Images as sampled signals](01-images-as-signals.md)

## Learning goals

- Continuous scenes, spatial frequency, and the Fourier transform. Use a 1D example before the 2D frequency-domain explanation.
- The Nyquist idea and signal bandwidth. Why sampling below the Nyquist rate folds high frequencies into false low ones (aliasing).
- Show how stripes produce moiré under decimation and how antialiasing (low-pass) filtering changes that result.
- The point spread function (PSF), blur kernels, defocus, and motion blur. The optical and modulation transfer functions (OTF and MTF).
- Sensor sampling: pixel integration, fill factor, and the Bayer color filter array. Is a given camera limited by diffraction or by pixel pitch?

## Lab

- Decimate a zone plate with and without a low-pass filter. Plot both spectra and explain where the moiré comes from.
- Blur a point source with Gaussian, disk (defocus), and line (motion) kernels and compare their frequency responses.

## Primary reading

- **Shannon** (Proc. IRE 1949) — [*Communication in the Presence of Noise*](https://doi.org/10.1109/JRPROC.1949.232969)
- **Smith** (online book) — [*The Scientist and Engineer's Guide to DSP, chapter 3: ADC and DAC*](https://www.dspguide.com/ch3.htm)

<!--
WRITING SCAFFOLD (invisible on the website)
1. When you start this page, change `status: planned` to `status: draft` in the front matter.
2. Move the sections you need above this comment and fill them in. Delete the ones you don't need.
3. When the page is finished, set `status: done` and add an entry to the study log.

## Why it matters

## The idea in plain language

## How it works
Inputs and outputs, assumptions, processing flow. Equations or tensor shapes.

## Worked example

## Minimal code

## Strengths and failure modes

## Quick check
1.
2.
3.

## Where does the detail come from?

## Notes and open questions
-->
