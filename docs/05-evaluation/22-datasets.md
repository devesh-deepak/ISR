---
description: "Which images do SR models learn from and get tested on, and what hidden assumptions come with them?"
status: planned
---

# Datasets and benchmarks

*Which images do SR models learn from and get tested on, and what hidden assumptions come with them?*
{ .bb-lead }

**Before this:** [14. Training an SR model](../03-dl-foundations/14-training.md)
{ .bb-prereq }

!!! plan "Plan for this page"

    **Learning goals**

    - Training, validation, and test splits. DIV2K and Flickr2K (together DF2K) for training; Set5, Set14, BSD100, Urban100, and Manga109 as common evaluation collections.
    - Where each test set came from: Set5 (2012), Set14 (2010), BSD100 (2001), Urban100 (2015), and Manga109 (2015–2017).
    - Earlier and newer training sets: T91, General100, BSD200, OST, DIV8K, and LSDIR.
    - Synthetic paired data, carefully captured and aligned real pairs (RealSR, DRealSR, City100, SR-RAW), and unpaired real photos (RealSRSet, RealLQ250).
    - A preview of domain datasets: faces (FFHQ), text (TextZoom), video (REDS, Vimeo-90K, Vid4), and bursts (BurstSR).
    - Document split provenance, resize implementation, scale, seed, preprocessing, image alignment, and licensing before publishing benchmark examples.

??? note "Further reading"

    - **Timofte et al.** (CVPRW 2017) — [*NTIRE 2017 challenge on single image super-resolution: methods and results*](https://openaccess.thecvf.com/content_cvpr_2017_workshops/w12/html/Timofte_NTIRE_2017_Challenge_CVPR_2017_paper.html)
    - **Agustsson & Timofte** (CVPRW 2017) — [*NTIRE 2017 challenge on single image super-resolution: dataset and study (DIV2K)*](https://openaccess.thecvf.com/content_cvpr_2017_workshops/w12/html/Agustsson_NTIRE_2017_Challenge_CVPR_2017_paper.html)
    - **Cai et al.** (ICCV 2019) — [*Toward real-world single image super-resolution: a new benchmark and a new model (RealSR)*](https://openaccess.thecvf.com/content_ICCV_2019/papers/Cai_Toward_Real-World_Single_Image_Super-Resolution_A_New_Benchmark_and_a_ICCV_2019_paper.pdf)
    - **Li et al.** (CVPRW 2023) — [*LSDIR: a large scale dataset for image restoration*](https://openaccess.thecvf.com/content/CVPR2023W/NTIRE/html/Li_LSDIR_A_Large_Scale_Dataset_for_Image_Restoration_CVPRW_2023_paper.html)
    - **Martin et al.** (ICCV 2001) — [*A database of human segmented natural images and its application to evaluating segmentation algorithms (BSD)*](https://doi.org/10.1109/ICCV.2001.937655)
    - **Matsui et al.** (Multimedia Tools and Applications 2017) — [*Sketch-based Manga Retrieval using Manga109 Dataset*](https://arxiv.org/abs/1510.04389)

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
