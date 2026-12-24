<a name="page-top"></a>
<h1 align="center">CCF</h1>
<p align="center">
  <strong>Complementarity-Driven Cross-Detector Fusion</strong><br>
  <em>Defect detection in electronics manufacturing</em>
</p>

<p align="center">
  <a href="#quick-start"><img src="https://img.shields.io/badge/Python-3.10%2B-154687?logo=python&amp;logoColor=white" alt="Python 3.10 or newer"></a>
  <a href="demos/README.md"><img src="https://img.shields.io/badge/CCF-fusion_demo-582582" alt="CCF fusion demo"></a>
  <a href="demos/vtros_case/README.md"><img src="https://img.shields.io/badge/V--TROS-measured_grid-147451" alt="V-TROS measured grid"></a>
</p>
<p align="center">
  <a href="#framework">🧩 Framework</a> &nbsp;·&nbsp;
  <a href="#validation-grid-example">📐 Validation</a> &nbsp;·&nbsp;
  <a href="#datasets">🗂️ Datasets</a> &nbsp;·&nbsp;
  <a href="#quick-start">⚡ Quick start</a> &nbsp;·&nbsp;
  <a href="#release-status">📦 Releases</a>
</p>

**CCF** combines two trained detectors for defect inspection in electronics manufacturing. A detector with lower overall accuracy can still find cracks that a stronger detector misses. CCF uses validation images to identify the defect classes where the two models complement each other.

## Framework

[Figure index](assets/README.md)

![CCF on SSGD: crack detections from both models enter fusion, while the main detector’s spot detections pass through unchanged.](assets/overview.png)

For selected classes, CCF ranks detections from both models and removes duplicates. It can retain an auxiliary detection even when the main detector misses the defect entirely. For all other classes, the main detector’s boxes, labels, and scores stay unchanged. Neither model needs retraining.

## Validation-grid example

**Validation-guided Target-Recovery Objective Search (V-TROS)** selects target classes and fusion settings on validation images. The configuration stays fixed during testing.

![Exploratory validation surfaces for SSGD, CPS2D, and OA-DET, with a star at each sampled maximum.](assets/measured_exploratory_surfaces_900dpi.png)

⭐ The stars mark the best settings in these exploratory grids, not the final configurations used in the paper.

## Datasets

We study three inspection settings: exposed screen glass, patterned ceramic package substrates, and dense OLED arrays.

![Exposed screen glass, patterned ceramic substrates, and dense OLED arrays](assets/inspection_regimes.png)

| Dataset | Target | Inspection challenge | Access |
|---|---|---|---|
| **SSGD** | `crack` | Thin, curved cracks in glass | Public · [ICASSP 2023](https://doi.org/10.1109/ICASSP49357.2023.10096682) · [Repository](https://github.com/VincentHancoder/SSGD) |
| **CPS2D** | `cps-1` | Defects resembling substrate patterns | Public subset · [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Yu_Anomaly_Detection_of_Integrated_Circuits_Package_Substrates_Using_the_Large_ICCV_2025_paper.html) · [Repository](https://github.com/Bingyang0410/CPS2D-AD) |
| **OA-DET** | `poa-unknown` | Tiny defects in dense OLED arrays | Release planned |

We use the LB101 and LB201 subsets of SSGD. CPS2D refers to the ceramic package substrate subset of CPS2D-AD.

## Quick start

The fusion demo runs on **Python 3.10+** with the standard library alone. No GPU, weights, or dataset are required.

```bash
git clone https://github.com/ziqianhang-oss/CCF-Cross-Detector-Fusion.git
cd CCF-Cross-Detector-Fusion
python demos/ccf_demo.py
```

[▶ Walk through the fusion demo](demos/README.md) &nbsp;·&nbsp; [📐 Plot the SSGD validation surface](demos/vtros_case/README.md)

## Release status

This repository accompanies *CCF: Complementarity-Driven Cross-Detector Fusion for Defect Detection in Electronics Manufacturing*.

This repository currently includes a fusion demo with synthetic detections and a plotting example with measured validation data. We plan to release the research implementation, experiment configurations, and evaluation scripts when the paper is published.

## Team / Contributors

<p align="center">
  <a href="https://github.com/ziqianhang-oss"><img src="https://github.com/ziqianhang-oss.png?size=112" width="56" height="56" alt="ziqianhang-oss" title="ziqianhang-oss"></a>
  <a href="https://github.com/jm200485050549-hub"><img src="https://github.com/jm200485050549-hub.png?size=112" width="56" height="56" alt="jm200485050549-hub" title="jm200485050549-hub"></a>
  <a href="https://github.com/EntropyG"><img src="https://github.com/EntropyG.png?size=112" width="56" height="56" alt="EntropyG" title="EntropyG"></a>
  <a href="https://github.com/ime-alt"><img src="https://github.com/ime-alt.png?size=112" width="56" height="56" alt="ime-alt" title="ime-alt"></a>
</p>
<p align="center">
  <a href="https://github.com/ziqianhang-oss">ziqianhang-oss</a> ·
  <a href="https://github.com/jm200485050549-hub">jm200485050549-hub</a> ·
  <a href="https://github.com/EntropyG">EntropyG</a> ·
  <a href="https://github.com/ime-alt">ime-alt</a>
</p>

<p align="center"><a href="https://github.com/ziqianhang-oss/CCF-Cross-Detector-Fusion/issues">Report an issue or share feedback ↗</a> &nbsp;·&nbsp; <a href="#page-top">Back to top ↑</a></p>
