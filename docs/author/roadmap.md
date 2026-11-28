---
description: "Reading tracks, part dependencies, and pace."
---

# Roadmap and reading tracks

Use it to plan the writing order; publish a track on the course plan once its pages are done.

## How the parts depend on each other

```mermaid
flowchart TD
  P0["Start here · Lessons 1–4"] --> P1["I · Image formation"]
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

Solid arrows are direct prerequisites. The dashed arrow marks the return to multi-frame reconstruction in burst and video SR.

## Reading tracks

=== "Beginner"

    [Lesson 1](../00-start-here/01-problem-statement.md) → [Lesson 2](../00-start-here/02-first-upscale.md) →
    [Lesson 3](../00-start-here/03-measure-psnr.md) → [Lesson 4](../00-start-here/04-first-learned-model.md).
    Blur, sampling, and aliasing are introduced by referring back to what these lessons showed.

=== "Full course"

    Everything in order, from [Lesson 1](../00-start-here/01-problem-statement.md) to the [capstone](../11-synthesis/56-capstone.md).

=== "First learned model"

    [12. Neural networks](../03-dl-foundations/12-neural-networks.md) → [13. CNN concepts](../03-dl-foundations/13-cnn-concepts.md) →
    [14. Training](../03-dl-foundations/14-training.md) → [15. SRCNN](../04-cnn-architectures/15-srcnn.md) →
    [16. Where & how to upsample](../04-cnn-architectures/16-upsampling-layers.md) → [17.4 ESPCN](../04-cnn-architectures/17-deeper-faster/04-espcn.md) →
    [18.2 EDSR](../04-cnn-architectures/18-residual-dense/02-edsr-mdsr.md) → [24. Reproducible evaluation](../05-evaluation/24-protocol.md).
    SRCNN enlarges with bicubic before the network, so PixelShuffle is introduced after it, with ESPCN.

=== "Advanced comparisons"

    [8. Classical priors](../02-classical/08-spatial-reconstruction/index.md) and [10. patch learning](../02-classical/10-example-based/index.md) →
    [26. GANs](../06-perceptual-real-world/26-perceptual-gans/index.md) and [27. blind SR](../06-perceptual-real-world/27-blind-sr/index.md) →
    [32.2 SwinIR](../07-transformers/32-ipt-swinir/02-swinir.md) → [38. Conditional diffusion](../08-generative/38-diffusion-sr/index.md) →
    [55. Deployment](../10-video-deployment/55-deployment.md) and [56. capstone](../11-synthesis/56-capstone.md)

=== "Practitioner"

    [Lessons 1–3](../00-start-here/01-problem-statement.md) → [3. Degradation model](../01-image-formation/03-degradation-model.md) →
    [28. Real degradations](../06-perceptual-real-world/28-real-degradations/index.md) → [23. Metrics](../05-evaluation/23-metrics.md) →
    [40. Text-to-image priors](../08-generative/40-t2i-priors/index.md) → [43. Hallucination](../08-generative/43-hallucination-uncertainty.md) →
    [55. Deployment](../10-video-deployment/55-deployment.md) → [57. Trust & ethics](../11-synthesis/57-trust-ethics.md)

## Pace

| Part | Chapters | Pages | Weeks at 5 pages a week |
| --- | --- | --- | --- |
| [Start here](../00-start-here/01-problem-statement.md) | Lessons 1–4 | 4 | 1 |
| [Part I · Image formation](../01-image-formation/index.md) | 1–4 | 4 | 1 |
| [Part II · Classical methods](../02-classical/index.md) | 5–11 | 23 | 5 |
| [Part III · Deep learning foundations](../03-dl-foundations/index.md) | 12–14 | 3 | 1 |
| [Part IV · CNN architectures](../04-cnn-architectures/index.md) | 15–21 | 24 | 5 |
| [Part V · Data, metrics & evaluation](../05-evaluation/index.md) | 22–24 | 3 | 1 |
| [Part VI · Perceptual & real-world SR](../06-perceptual-real-world/index.md) | 25–30 | 22 | 4 |
| [Part VII · Transformers & beyond](../07-transformers/index.md) | 31–35 | 13 | 3 |
| [Part VIII · Generative SR](../08-generative/index.md) | 36–43 | 23 | 5 |
| [Part IX · Arbitrary scale & domains](../09-specialized/index.md) | 44–51 | 12 | 2 |
| [Part X · Burst, video & deployment](../10-video-deployment/index.md) | 52–55 | 10 | 2 |
| [Part XI · Synthesis](../11-synthesis/index.md) | 56–59 | 4 | 1 |
| [Reference](../appendix/index.md) | — | 9 | 2 |
| **Total** | | **154** | **≈ 31** |
