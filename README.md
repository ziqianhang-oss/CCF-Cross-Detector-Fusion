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
  <a href="#evaluation">📊 Evaluation</a> &nbsp;·&nbsp;
  <a href="#quick-start">⚡ Quick start</a> &nbsp;·&nbsp;
  <a href="#release-status">📦 Releases</a>
</p>

A detector that performs worse overall can still find cracks that a stronger detector misses. **CCF** measures this advantage class by class on validation images. It then combines predictions only for the selected classes, leaving the main detector’s other predictions intact. Neither detector needs retraining.

## Framework

[![SSGD example: spot detections bypass fusion while two crack boxes are rescored, ranked and filtered.](assets/overview.png)](assets/framework.pdf)

**Glass inspection on SSGD** &nbsp;·&nbsp; [PDF ↗](assets/framework.pdf)

Both detectors find the same crack. Rescoring reverses the order of their overlapping boxes, so non-maximum suppression (NMS) keeps the auxiliary box.

| Detection | Raw score → ranking score | Result |
|:---|:---:|:---|
| Main · spots (blue) | 0.70 / 0.84 / 0.82 → unchanged | All three bypass fusion. |
| Main · crack (cyan) | 0.75 → 0.75 | NMS removes the lower-ranked box. |
| Auxiliary · crack (purple) | 0.48 → **1.00** | CCF retains the box shown in red. |

<details>
<summary><strong>Reading the curves and the red label</strong></summary>

The cyan diagonal represents the main detector’s unchanged score. For this SSGD example, the dashed purple curve shows the square root of the auxiliary score. The solid purple curve shows the result after scaling by 1.45 and capping at 1. The shaded band marks the difference.

**0.4819 → 0.6942 → 1.0065 → 1.00** &nbsp;·&nbsp; Raw score → square root → gain → cap (rounded for display)

The red label **0.61** comes from a separate calibration on validation data. It is for display only; NMS uses the ranking score **1.00**.

</details>

### Selective fusion

1. **Select classes.** Identify classes where the auxiliary detector recovers missed defects. Preserve all non-target predictions from the main detector.
2. **Rank candidates.** Align class labels, filter by source, and rescore the target boxes. An auxiliary detection can enter the result even if the main detector produced no corresponding box.
3. **Remove duplicates.** Apply NMS within each target class, keep at most *K* target boxes per image, and merge them with the preserved predictions.

## Validation-grid example

**Complementarity is directional.** For each class, we measure the fraction of the main detector’s misses that the auxiliary detector finds. The lower row of the framework figure shows a separate validation image with two annotated crack segments. The main detector matches only the right segment `(0, 1)`. The auxiliary detector matches both `(1, 1)`, recovering the left segment.

**Validation-guided Target-Recovery Objective Search (V-TROS)** selects target classes and fusion settings from a finite grid. It weighs detection performance against false positives and the number of retained boxes. We fix the selected configuration before evaluating it on held-out images.

[![Validation objective relative to the main detector on SSGD, CPS2D, and OA-DET](assets/measured_exploratory_surfaces_900dpi.png)](assets/measured_exploratory_surfaces.pdf)

**35 threshold pairs × 6 gains × 4 quotas = 840 evaluations per dataset.** Surface height shows the best objective at each threshold pair relative to the main detector. The miniature surface in the framework figure uses the same data as the SSGD panel.

> ⭐ Stars mark the best sampled settings in these exploratory grids, not the paper’s final configurations.

The [standalone SSGD example →](demos/vtros_case/README.md) holds the gain and quota fixed and plots **840 distinct threshold pairs**.

## Datasets

The three inspection settings differ in defect shape, background structure, and imaging conditions.

![Exposed screen glass, patterned ceramic substrates, and dense OLED arrays](assets/inspection_regimes.png)

| Dataset | Target | Inspection challenge | Access |
|---|---|---|---|
| **SSGD** | `crack` | Thin, curved cracks in glass | Public · [ICASSP 2023](https://doi.org/10.1109/ICASSP49357.2023.10096682) · [Repository](https://github.com/VincentHancoder/SSGD) |
| **CPS2D** | `cps-1` | Defects resembling substrate patterns | Public subset · [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Yu_Anomaly_Detection_of_Integrated_Circuits_Package_Substrates_Using_the_Large_ICCV_2025_paper.html) · [Repository](https://github.com/Bingyang0410/CPS2D-AD) |
| **OA-DET** | `poa-unknown` | Tiny defects in dense OLED arrays | Release planned |

We use the LB101 and LB201 screen-glass images from SSGD. CPS2D refers to the public ceramic package-substrate subset of CPS2D-AD. For OLED array inspection, CCF also refines target boxes using both detectors and screens candidates for reliability.

## Evaluation

We compare CCF with the main detector, direct merging, and other fusion methods on the same held-out images. We report average precision for the target class and mean average precision across classes.

| Research focus | Evidence |
|---|---|
| Missed defects and false alarms | We count recovered defects on images containing the target class and false alarms on images without it. |
| Localization | For cracks spanning multiple boxes, we examine how box width, placement, and fragmentation affect agreement with the annotations. |
| Component contributions | We trace predictions through the fusion stages and separately remove individual components to measure their effects. |
| Uncertainty | We compare methods on the same 10,000 paired bootstrap samples of test images, keeping the detectors and settings fixed. |
| Deployment | We time detector inference and fusion separately, and report throughput and peak GPU memory use. Timing excludes data loading and metric computation. |

## Quick start

**Python 3.10+** &nbsp;·&nbsp; Standard library only &nbsp;·&nbsp; No GPU, weights, or dataset required

```bash
git clone https://github.com/ziqianhang-oss/CCF-Cross-Detector-Fusion.git
cd CCF-Cross-Detector-Fusion
python demos/ccf_demo.py
```

The demo uses fictional detections. It checks the fusion rules and prints three boxes: an unchanged non-target detection, a main target detection, and a target found only by the auxiliary detector.

[▶ Walk through the detections](demos/README.md) &nbsp;·&nbsp; [▦ Inspect the validation grid](demos/vtros_case/grid_normalized.csv)

## Release status

This repository accompanies *CCF: Complementarity-Driven Cross-Detector Fusion for Defect Detection in Electronics Manufacturing*.

- ✅ **Available now** &nbsp;·&nbsp; [Fusion demo](demos/ccf_demo.py) and [validation-surface example](demos/vtros_case/README.md)
- 🗓️ **Planned upon publication** &nbsp;·&nbsp; Research implementation, experiment configurations, and evaluation scripts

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
