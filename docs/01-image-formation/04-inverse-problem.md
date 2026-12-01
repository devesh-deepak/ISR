---
description: "Learn why many HR images fit the same LR image, how an image prior helps choose among them, and how the types of super-resolution differ."
status: done
hide:
  - footer
---

# The inverse problem and types of super-resolution

If many HR images fit the same LR image, which one should a method return? Build three different HR images that
downsample to the same LR image, then see how an image prior and the choice of estimate pick one.
{ .bb-lead }

**Before this:** [3. The degradation model](03-degradation-model.md)
{ .bb-prereq }

## Three HR images, one LR image

Take the cat in grayscale, made with Pillow's `convert("L")`, as the HR image $x$. Lesson 1 averaged 2 × 2 blocks.
Here each 4 × 4 block of $x$ becomes one pixel of the LR image $y$, the mean of its 16 values. This block averaging
is the degradation $A$, so $y=Ax$ is a 64 × 64 image and the scale factor is $s=4$. Now look for other HR images
that $A$ maps to the same $y$.

<figure class="bb-gallery bb-gallery--three" style="--item: 256px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![Blocky grayscale cat: each 4 × 4 block holds one LR value](../assets/img/image-formation/inverse-blocks.png){ width="256" height="256" }<span class="bb-gallery__label">Copy into blocks</span></div>
<div class="bb-gallery__item" markdown="span">![Grayscale cat with whiskers and fine fur](../assets/img/image-formation/inverse-original.png){ width="256" height="256" }<span class="bb-gallery__label">Original</span></div>
<div class="bb-gallery__item" markdown="span">![Blocky cat covered with fine concentric rings](../assets/img/image-formation/inverse-rings.png){ width="256" height="256" }<span class="bb-gallery__label">Blocks plus rings</span></div>
</div>
<figcaption>Three 256 × 256 HR images, shown at full size, with exactly the same 4 × 4 block averages. Block averaging turns each of them into the same 64 × 64 LR image.</figcaption>
</figure>

- **Copy into blocks.** Put each LR value into all 16 pixels of its block. The block's average is that value, so
  the estimate fits $y$. It adds no detail inside any block.
- **Original.** We made $y$ from $x$, so $x$ fits $y$.
- **Blocks plus rings.** Take the zone plate from Lesson 3, subtract the average of each of its 4 × 4 blocks, and
  add what is left to the blocks. Each added pattern averages to zero inside its block, so $y$ does not change.

All three estimates are *data-consistent*: applying $A$ to each gives back $y$ (Lesson 1). Nothing in $y$ says
which one is the photo.

??? question "Which of the three would you return, and why?"
    The original, because you know that cats have whiskers and fur, not square blocks or rings. That knowledge
    is not in $y$. It is an *image prior*, and the rest of this chapter is about using one.

## Check the block averages

Put these three files in one folder:

- 256 × 256 HR photo. [Download `cat-original.png`](../assets/img/lessons/cat-original.png){ download="cat-original.png" }
- 256 × 256 zone plate. [Download `zoneplate-hr.png`](../assets/img/lessons/zoneplate-hr.png){ download="zoneplate-hr.png" }
- The PSNR helper from Lesson 3. [Download `psnr.py`](../assets/code/psnr.py){ download="psnr.py" }

Then save `null_space.py` and run `python null_space.py`. [Download `null_space.py`](../assets/code/null_space.py){ download="null_space.py" }

```python title="null_space.py"
--8<-- "assets/code/null_space.py"
```

```text
blocks   max |Ax-y| 0e+00  PSNR 27.00 dB
original max |Ax-y| 0e+00  PSNR   inf dB
rings    max |Ax-y| 3e-14  PSNR 19.09 dB
```

`down` applies $A$, and `up` copies each LR value into its block. `gain` weakens the rings in blocks close to
black or white, so every value stays between 0 and 255. Multiplying a block's pattern by one number keeps its
average at zero.

The middle column is the largest gap between $A\hat{x}$ and $y$ over all 4,096 LR pixels. All three estimates fit:
3e-14 is floating-point rounding. Only PSNR against the grayscale original separates them, and a real application
has no original to compare with. The script also saves `hr-blocks.png`, `hr-original.png`, and `hr-rings.png`.
Saving rounds each value to a whole number, which moves a block average by at most half a gray level.

## What the LR image fixes and what it cannot see

The *null space* of $A$ holds every HR pattern $z$ that the degradation erases, so that $Az=0$. For block averaging,
these are the patterns that average to zero in every block. Adding one to a consistent estimate gives another
consistent estimate, because $A(\hat{x}+z)=A\hat{x}+Az=y$.

Split the original the same way. Write $A^{\dagger}$ for the operation that copies each LR value into its block, the
*pseudo-inverse* of $A$. Then $x=A^{\dagger}y+(x-A^{\dagger}y)$. The first part is the copied blocks. The second part
averages to zero in every block, so it lies in the null space. It is the part of $x$ that $y$ cannot see.

<figure class="bb-gallery bb-gallery--two" style="--item: 256px" markdown>
<div class="bb-gallery__row" markdown>
<div class="bb-gallery__item" markdown="span">![The original minus its copied blocks, around middle gray: whiskers, eye outlines, and fur texture](../assets/img/image-formation/inverse-detail.png){ width="256" height="256" }<span class="bb-gallery__label">Detail of the original</span></div>
<div class="bb-gallery__item" markdown="span">![The added ring pattern around middle gray](../assets/img/image-formation/inverse-detail-rings.png){ width="256" height="256" }<span class="bb-gallery__label">Added rings</span></div>
</div>
<figcaption>The null-space parts of the original and of the rings image, shown around middle gray (128). Each averages to zero in every 4 × 4 block. The whiskers, the outlines of the eyes, and the texture of the fur all live in this part.</figcaption>
</figure>

Count the numbers. The grayscale $x$ has 256 × 256 = 65,536 values, and $y$ fixes one average per block: 4,096
equations. That leaves 65,536 − 4,096 = 61,440 independent ways to change $x$ without changing $y$, so the null
space has 61,440 dimensions. Fifteen of every 16 numbers in $x$ are free. Every consistent estimate has the form

$$
\hat{x}=A^{\dagger}y+z,\qquad Az=0.
$$

$A^{\dagger}y$ is the same for all of them, and super-resolution is the choice of $z$. Of all consistent estimates,
$A^{\dagger}y$ has the smallest sum of squared values, so it is also called the *minimum-norm* estimate.

Chapter 3's small example shows the same structure. With $x=[x_1,x_2,x_3,x_4]$, pair averaging gives
$y=[(x_1+x_2)/2,\,(x_3+x_4)/2]$. The null space contains $[1,-1,0,0]$ and $[0,0,1,-1]$: raising one pixel of a
pair and lowering the other by the same amount keeps the pair's average. Here $A^{\dagger}=2A^\top$, and
$A^{\dagger}y=[y_1,y_1,y_2,y_2]$ copies each value. Every consistent estimate is $[y_1+a,\,y_1-a,\,y_2+b,\,y_2-b]$ for
some numbers $a$ and $b$.

<figure class="bb-diagram" markdown="0">
  <div class="bb-diagram__panels" data-search-exclude="true">
--8<-- "assets/diagrams/inverse-pair.svg"
  </div>
  <figcaption>Every pair of values with average 100 lies on the line. Copying the average gives 100 and 100. A null-space step moves along the line: it raises one pixel and lowers the other by the same amount.</figcaption>
</figure>

??? question "At s = 2, how many of every four HR values does block averaging leave free?"
    Three. Each 2 × 2 block gives one equation for four values, so three independent changes per block keep its
    average.

## Why super-resolution is ill-posed

Hadamard called a problem *well-posed* when it passes three tests:

1. **Existence.** Some $x$ fits the data.
2. **Uniqueness.** Only one $x$ fits.
3. **Stability.** Small changes in the data cause small changes in the answer.

A problem that fails any test is *ill-posed*. Block averaging passes the first test, because copying $y$ into
blocks always fits. It fails the second, as the three images show. Copying is stable: noise in $y$ is copied,
not amplified.

Stability fails once the degradation includes blur. Chapter 2 described a blur by the fraction of each frequency's
contrast that it keeps. Undoing the blur divides each frequency by that fraction, and divides the noise at that
frequency too. The 7 × 7 Gaussian kernel with $\sigma=1.6$ keeps 49.1% at 0.125 cycles per pixel, the finest
detail a ×4 LR grid can hold, and 2.2% at 0.25 cycles per pixel, the ×2 limit. Dividing amplifies the noise at
those frequencies 2.0 and 46.3 times. The kernel's response even crosses zero near 0.435 cycles per pixel. A
stripe pattern at that frequency disappears, and no division brings it back.

??? tip "Show the calculation"
    The 7 × 7 kernel is one 7-tap kernel applied along rows and then columns, so for a pattern that varies
    along one axis only the 7-tap kernel matters. [Download `blur_response.py`](../assets/code/blur_response.py){ download="blur_response.py" }

    ```python title="blur_response.py"
    --8<-- "assets/code/blur_response.py"
    ```

    ```text
    0.125 cycles/pixel: keeps 0.491, noise x2.0
    0.25 cycles/pixel: keeps 0.022, noise x46.3
    ```

Block averaging gives 4,096 equations for 65,536 unknowns, so the problem is *underdetermined*. A quantity is
*identifiable* if the data could determine it in principle. The null-space part of $x$ is not: no algorithm can
recover it from $y$ alone. Something besides $y$ has to supply it, either a prior about what images look like or
more observations, such as several shifted frames ([Chapter 7](../02-classical/07-multiframe-reconstruction.md)).

## A prior picks one consistent image

Data consistency narrows the answer to the *consistent set*, every $\hat{x}$ with $A\hat{x}=y$. When $y$ contains
noise $n$ with standard deviation $\sigma$, an estimate that fits $y$ exactly also fits the noise, so we accept
estimates whose $A\hat{x}$ differs from $y$ by about $\sigma$ per pixel. An *image prior* ranks the members of
that set. Photos have smooth regions, sharp edges, and textures such as fur, but rarely rings that change from
bright to dark at every pixel. Classical methods write the choice as one optimization:

$$
\hat{x}=\arg\min_{x}\ \lVert Ax-y\rVert^{2}+\lambda R(x).
$$

The first term measures how far $Ax$ is from $y$. The *regularizer* $R(x)$ is large for images that the prior
considers unlikely, and the weight $\lambda$ balances the two terms.
[Chapter 8](../02-classical/08-spatial-reconstruction/index.md) solves this problem.

The degradation $A$ and the prior are separate modeling choices. A wrong $A$, such as block averaging for a photo
that a camera blurred and downsampled, makes consistency point to the wrong set. A wrong prior picks the wrong
member of the right set.

## Mean, mode, or sample

Probability gives the same idea a precise form. The *prior* $p(x)$ says how likely each HR image is before we
see $y$. The *likelihood* $p(y \mid x)$ says how likely the observation is if $x$ were the truth. Without noise,
it is zero for every inconsistent $x$. Bayes' rule combines them into the *posterior*:

$$
p(x \mid y)\propto p(y \mid x)\,p(x).
$$

The posterior can still spread over many images, so a method must also decide which single image to return:

- The *posterior mean* averages the candidates, weighted by probability. It has the lowest expected squared error,
  so it is called the minimum mean squared error (MMSE) estimate, $\hat{x}_{\mathrm{MMSE}}$.
- The *posterior mode* is the single most probable image, the maximum a posteriori (MAP) estimate,
  $\hat{x}_{\mathrm{MAP}}$.
- A *posterior sample* draws one image at random, with the posterior's probabilities.

Return to Lesson 1's patches, where one LR pixel has the value 100. Suppose the prior allows only patch A, a flat
100, and patch B, a checkerboard of 0 and 200, and rates them equally likely. Both fit $y$, so the posterior gives
each a probability of ½.

<figure class="bb-patches" markdown="0">
  <div class="bb-patches__row" role="img" aria-label="Patch A has four pixels of value 100. Patch B is a checkerboard of 0 and 200. Their pixel-by-pixel mean is a checkerboard of 50 and 150.">
    <div class="bb-patch">
      <div class="bb-patch__grid">
        <span class="bb-patch__cell" style="background:#646464;color:#ffffff">100</span><span class="bb-patch__cell" style="background:#646464;color:#ffffff">100</span>
        <span class="bb-patch__cell" style="background:#646464;color:#ffffff">100</span><span class="bb-patch__cell" style="background:#646464;color:#ffffff">100</span>
      </div>
      <span class="bb-patch__name">Patch A</span>
    </div>
    <div class="bb-patch">
      <div class="bb-patch__grid">
        <span class="bb-patch__cell" style="background:#000000;color:#ffffff">0</span><span class="bb-patch__cell" style="background:#c8c8c8;color:#111111">200</span>
        <span class="bb-patch__cell" style="background:#c8c8c8;color:#111111">200</span><span class="bb-patch__cell" style="background:#000000;color:#ffffff">0</span>
      </div>
      <span class="bb-patch__name">Patch B</span>
    </div>
    <div class="bb-patch">
      <div class="bb-patch__grid">
        <span class="bb-patch__cell" style="background:#323232;color:#ffffff">50</span><span class="bb-patch__cell" style="background:#969696;color:#111111">150</span>
        <span class="bb-patch__cell" style="background:#969696;color:#111111">150</span><span class="bb-patch__cell" style="background:#323232;color:#ffffff">50</span>
      </div>
      <span class="bb-patch__name">Their mean</span>
    </div>
  </div>
  <figcaption>The posterior mean of two equally likely patches averages them pixel by pixel: (100 + 0) / 2 = 50 and (100 + 200) / 2 = 150. Its four values still average to 100, but it looks like neither patch.</figcaption>
</figure>

The mean is consistent, and its error is 50 at every pixel whichever patch is true, so its MSE is 2,500. Returning
A has an MSE of 0 if A is true and 10,000 if B is true, 5,000 on average. Returning B, or a random sample, also
averages 5,000. The mean halves the expected MSE, worth about 3 dB of PSNR (Lesson 3), by blending two sharp
patterns into a faint one that never occurs. Here the MAP estimate is a tie between A and B. With a prior that
favored flat patches, it would return A every time.

This is why super-resolution methods look so different. A network trained to minimize MSE learns to approximate
the posterior mean: where many textures fit $y$, it returns their blend, so fur and grass come out smooth. GANs
and diffusion models aim for outputs that look like posterior samples. Their textures look real, but the exact
strands may differ from the photo. [Chapter 25](../06-perceptual-real-world/25-perception-distortion.md) measures
this trade-off.

??? question "If A has probability 0.9 and B has 0.1, what are the mean and its expected MSE?"
    The mean is 0.9 A + 0.1 B, a checkerboard of 90 and 110. Its MSE is 100 if A is true and 8,100 if B is true,
    so its expected MSE is 0.9 × 100 + 0.1 × 8,100 = 900. Always returning A gives 1,000. The MAP estimate is A.

## Types of super-resolution

The same ideas sort super-resolution problems into types. More observations add equations and shrink the null
space. A reference image adds a prior taken from a similar photo. An unknown degradation must be estimated along
with $x$.

| Type | The method gets | See |
| --- | --- | --- |
| Single-image (SISR) | one LR image $y$ | [Chapter 15](../04-cnn-architectures/15-srcnn.md) |
| Multi-image or burst | several shifted LR images of one scene | [Chapter 7](../02-classical/07-multiframe-reconstruction.md) |
| Video | consecutive frames of a moving scene | [Chapter 53](../10-video-deployment/53-video/index.md) |
| Reference-based (RefSR) | $y$ plus an HR photo with similar content | [Chapter 45](../09-specialized/45-reference-based.md) |

| Type | What is known about $A$ | See |
| --- | --- | --- |
| Non-blind | everything: kernel, scale, and noise level | [Chapter 3](03-degradation-model.md) |
| Blind | its form, but not its kernel or noise level | [Chapter 27](../06-perceptual-real-world/27-blind-sr/index.md) |
| Real-world | little: an unknown camera and Internet pipeline | [Chapter 28](../06-perceptual-real-world/28-real-degradations/index.md) |

Two more choices separate methods:

- **Scale.** A fixed-scale model handles one integer factor, such as ×2, ×3, or ×4, and is usually trained for
  that factor. An arbitrary-scale model accepts any factor, such as ×2.7
  ([Chapter 44](../09-specialized/44-arbitrary-scale/index.md)).
- **Training data.** Paired training uses matching LR and HR images. They are usually made by applying a chosen
  $A$ to HR photos, and sometimes captured with one camera at two focal lengths
  ([Chapter 29.1](../06-perceptual-real-world/29-other-formulations/01-real-pairs.md)). Unpaired training learns
  from LR and HR photos of different scenes ([Chapter 29.2](../06-perceptual-real-world/29-other-formulations/02-unpaired.md)).

## Common pitfalls

- **Taking consistency as proof.** $A\hat{x}=y$ shows that an estimate could have produced $y$, not that it did.
  The rings image passes the check.
- **Checking with the wrong degradation.** Consistency depends on the $A$ you assume. The copied blocks fit block
  averaging exactly. Downsample them with Pillow's bicubic filter instead, and the result differs from the
  bicubic-downsampled original by up to 14 gray levels.
- **Fitting the noise.** When $y$ is noisy, ask for $A\hat{x}$ within the noise level of $y$, not equal to it.
- **Rounding and clipping.** Saving to 8 bits moves block averages by up to half a gray level, and clipping to
  0–255 can move them further. Check consistency in floating point before you save.

??? note "Further reading"
    - **Bertero and Boccacci** (IOP Publishing 1998) — *Introduction to Inverse Problems in Imaging*, chapter 1:
      why inverting an imaging model is ill-posed.
    - **Blau and Michaeli** (CVPR 2018) — [*The Perception-Distortion Tradeoff*](https://arxiv.org/abs/1711.06077):
      why no estimate can be both the most accurate and the most natural-looking.
    - Wikipedia, [*Well-posed problem*](https://en.wikipedia.org/wiki/Well-posed_problem): Hadamard's three
      conditions.

*Photo by Stefan van der Walt (CC0). [Chelsea the cat, scikit-image sample data](https://scikit-image.org/docs/stable/api/skimage.data.html#skimage.data.chelsea).*
{ .bb-prereq }

[**Next** Course plan](../00-start-here/course-plan.md){ .bb-next }
