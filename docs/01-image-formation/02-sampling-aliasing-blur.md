---
description: "See why fine patterns turn into moiré when they are sampled too coarsely, and how blur changes a scene before it becomes pixels."
status: planned
---

# Sampling, aliasing, and blur

*Why do fine patterns turn into moiré, and what happens to a scene before it becomes pixels?*
{ .bb-lead }

**Before this:** [1. Images as sampled signals](01-images-as-signals.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Continuous scenes, spatial frequency, and the Fourier transform. Use a 1D example before the 2D frequency-domain explanation.
    - The Nyquist idea and signal bandwidth. Why sampling below the Nyquist rate folds high frequencies into false low ones (aliasing).
    - Show how stripes produce moiré under decimation and how antialiasing (low-pass) filtering changes that result.
    - The point spread function (PSF), blur kernels, defocus, and motion blur. The optical and modulation transfer functions (OTF and MTF).
    - Sensor sampling: pixel integration, fill factor, and the Bayer color filter array. Is a given camera limited by diffraction or by pixel pitch?

    **Lab**

    - Decimate a zone plate with and without a low-pass filter. Plot both spectra and explain where the moiré comes from.
    - Blur a point source with Gaussian, disk (defocus), and line (motion) kernels and compare their frequency responses.

??? note "Further reading"

    - **Shannon** (Proc. IRE 1949) — [*Communication in the Presence of Noise*](https://doi.org/10.1109/JRPROC.1949.232969)
    - **Smith** (online book) — [*The Scientist and Engineer's Guide to DSP, chapter 3: ADC and DAC*](https://www.dspguide.com/ch3.htm)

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
