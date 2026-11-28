---
description: "Choose a reading path through the notes, see how the parts depend on each other, and plan your pace."
---

# Roadmap and reading tracks

The notes are written to be read in order, but you don't have to. Pick a track below, or follow the full course.

## How the parts depend on each other

```mermaid
flowchart TD
  P0["0 · The problem"] --> P1["I · Image formation"]
  P1 --> P2["II · Classical methods"]
  P2 --> P3["III · Deep learning foundations"]
  P3 --> P4["IV · CNN architectures"]
  P4 --> P5["V · Evaluation"]
  P4 --> P7["VII · Transformers"]
  P4 --> P9["IX · Arbitrary scale & domains"]
  P5 --> P6["VI · Perceptual & real-world"]
  P6 --> P8["VIII · Generative SR"]
  P7 --> P8
  P7 --> P10["X · Burst, video & deployment"]
  P2 -.-> P10
  P8 --> P11["XI · Synthesis"]
  P9 --> P11
  P10 --> P11
```

Solid arrows are direct prerequisites. The dashed arrow marks the return to multi-frame reconstruction (Part II) in
burst and video SR.

## Reading tracks

=== "Full course"

    Everything, in order: from the [problem statement](01-problem-statement.md) to the [capstone](../11-synthesis/56-capstone.md).
    This is the track the notes are written for.

=== "First baseline"

    About one week. Build intuition before any learning.

    [0.1 Problem](01-problem-statement.md) → [2. Sampling & aliasing](../01-image-formation/02-sampling-aliasing-blur.md) →
    [3. Degradation model](../01-image-formation/03-degradation-model.md) → [5. Interpolation](../02-classical/05-interpolation/index.md) →
    [6. PSNR & SSIM](../02-classical/06-first-metrics.md)

=== "First learned model"

    About two weeks. Train and evaluate a real SR network.

    [14. Training pipeline](../03-dl-foundations/14-training.md) → [16. SRCNN](../04-cnn-architectures/16-srcnn.md) →
    [15. PixelShuffle](../03-dl-foundations/15-upsampling-layers.md) → [18.2 EDSR](../04-cnn-architectures/18-residual-dense/02-edsr-mdsr.md) →
    [24. Reproducible evaluation](../05-evaluation/24-protocol.md)

=== "Advanced comparisons"

    For readers who know the basics.

    [8. Classical priors](../02-classical/08-spatial-reconstruction/index.md) and [10. patch learning](../02-classical/10-example-based/index.md) →
    [26. GANs](../06-perceptual-real-world/26-perceptual-gans/index.md) and [27. blind SR](../06-perceptual-real-world/27-blind-sr/index.md) →
    [32.2 SwinIR](../07-transformers/32-ipt-swinir/02-swinir.md) → [38. Conditional diffusion](../08-generative/38-diffusion-sr/index.md) →
    [55. Deployment](../10-video-deployment/55-deployment.md) and [56. capstone](../11-synthesis/56-capstone.md)

=== "Practitioner"

    You need to upscale real images responsibly, soon.

    [0.1 Problem](01-problem-statement.md) → [3. Degradation model](../01-image-formation/03-degradation-model.md) →
    [28. Real degradations](../06-perceptual-real-world/28-real-degradations/index.md) → [23. Metrics](../05-evaluation/23-metrics.md) →
    [40. Text-to-image priors](../08-generative/40-t2i-priors/index.md) → [43. Hallucination](../08-generative/43-hallucination-uncertainty.md) →
    [55. Deployment](../10-video-deployment/55-deployment.md) → [57. Trust & ethics](../11-synthesis/57-trust-ethics.md)

## Pace

At one page a day the full course takes about 151 days; at five pages a week, about 30 weeks.

| Part | Chapters | Pages | Weeks at 5 pages a week |
| --- | --- | --- | --- |
| [Start here](01-problem-statement.md) | 0 | 3 | 1 |
| [Part I · Image formation](../01-image-formation/index.md) | 1–4 | 4 | 1 |
| [Part II · Classical methods](../02-classical/index.md) | 5–11 | 23 | 5 |
| [Part III · Deep learning foundations](../03-dl-foundations/index.md) | 12–15 | 4 | 1 |
| [Part IV · CNN architectures](../04-cnn-architectures/index.md) | 16–21 | 23 | 5 |
| [Part V · Data, metrics & evaluation](../05-evaluation/index.md) | 22–24 | 3 | 1 |
| [Part VI · Perceptual & real-world SR](../06-perceptual-real-world/index.md) | 25–30 | 22 | 4 |
| [Part VII · Transformers & beyond](../07-transformers/index.md) | 31–35 | 13 | 3 |
| [Part VIII · Generative SR](../08-generative/index.md) | 36–43 | 23 | 5 |
| [Part IX · Arbitrary scale & domains](../09-specialized/index.md) | 44–51 | 12 | 2 |
| [Part X · Burst, video & deployment](../10-video-deployment/index.md) | 52–55 | 10 | 2 |
| [Part XI · Synthesis](../11-synthesis/index.md) | 56–59 | 4 | 1 |
| [Appendices](../appendix/index.md) | — | 7 | 1 |
| **Total** | **0–59** | **151** | **≈ 30** |

## The running lesson

At every stage, ask where the proposed HR detail comes from. It may come from nearby observed pixels, multiple shifted
measurements, repeated patterns, training examples, a reference image, or a learned generative prior.
