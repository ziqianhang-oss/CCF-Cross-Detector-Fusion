# CCF: Complementarity-Driven Cross-Detector Fusion

Official project repository for the manuscript:

**CCF: Complementarity-Driven Cross-Detector Fusion for Defect Detection in Electronics Manufacturing**

> **Project preview.** A runnable educational demo and a measured validation-grid visualization are available below. The research implementation and reproducibility materials are planned for release upon publication. OA-DET release also requires data-sharing authorization.

[Quick start](#quick-start) · [Framework](#framework) · [Validation-grid example](#validation-grid-example) · [Datasets](#experimental-scope-and-data-provenance) · [Release status](#release-status)

## Overview

Automated optical inspection in electronics manufacturing spans markedly different visual regimes, from exposed glass surfaces and structured package substrates to densely patterned core arrays. These settings do not form a single detection problem with a steadily increasing level of difficulty. As defect morphology, characteristic scale, background regularity, image resolution, and acquisition conditions change, the dominant source of detector error changes as well.

This creates an important practical pattern: detector rankings vary across inspection regimes, and their failure sets overlap only partially. A detector that is weaker on aggregate can still recover a valuable subset of defects missed by a stronger model. The reverse contribution is not necessarily equal. Complementarity is therefore **pair-specific, class-conditional, and directional**, rather than a symmetric voting relationship.

CCF addresses this setting as a post-training fusion problem. An all-class main detector provides the primary predictions, and a complementary auxiliary detector supplies additional candidates. Fusion acts within a selected target-class scope, balancing missed-detection recovery against false-positive burden. Main predictions outside that scope retain their original boxes, classes, and scores.

The practical motivation is straightforward: an inspection system may already have a capable detector, yet still miss a particular type of defect. A second model can provide useful evidence for that class without replacing the entire detector. Whether the addition is worthwhile depends on the misses it recovers, the false alarms it introduces, and the cost of running the pair.

## Quick start

The educational demo runs on Python 3.10 or newer, with no additional packages, GPU, model downloads, or datasets:

```bash
git clone https://github.com/ziqianhang-oss/CCF-Cross-Detector-Fusion.git
cd CCF-Cross-Detector-Fusion
python demos/ccf_demo.py
```

It processes a small, explicitly fictional pair of detector outputs and prints the retained predictions. It illustrates target-class gating, auxiliary class mapping, source-aware score processing, deterministic class-wise NMS, a target quota, and preservation of non-target main predictions.

See the [demo guide](demos/README.md) for the input format, expected behavior, and limitations. Its hand-chosen settings are teaching examples, not the configurations used for the manuscript's experiments.

## Inspection regimes

<p align="center">
  <img src="assets/inspection_regimes.png" width="100%" alt="Representative electronic-manufacturing inspection regimes">
</p>

*Representative inspection regimes considered in the study: exposed glass surfaces, structured package substrates, and dense OLED core arrays.*

Across these regimes, defect salience and characteristic scale may decrease while repetitive structure and acquisition variability become more influential. This progression leads to qualitatively different failure modes:

- elongated or fragmented surface damage places strong demands on shape-sensitive localization;
- substrate defects may resemble normal conductive patterns, increasing background confusion;
- sparse array defects can be suppressed by scale, direction, illumination, or resolution changes.

The manuscript uses these regimes to test whether a common complementarity principle remains useful when the visual causes of detection failure change.

## Why detector complementarity matters

Single-model development usually improves a backbone, feature pyramid, attention mechanism, loss, or training recipe for a particular dataset. Such improvements remain valuable, but they do not eliminate architectural inductive bias. Models with different structures and capacities can prefer different defect scales, shapes, textures, and background patterns.

Aggregate accuracy alone cannot reveal this relationship. Two detectors with similar summary scores may miss different instances, while a lower-ranked detector may provide exclusive true positives for a specific class. CCF therefore studies a detector **pair** through directional recovery and risk, including:

- misses produced by the main detector;
- main-detector misses recovered by the auxiliary detector;
- auxiliary-only false positives;
- the accuracy and runtime cost of operating the pair.

This pairwise evidence is used to determine whether an auxiliary stream has useful residual value before it is allowed to affect final predictions.

## Why conventional fusion may be insufficient

Many established ensemble operators are designed for redundant observations. When several sources detect approximately the same object, duplicate suppression, overlap clustering, score calibration, or coordinate averaging can consolidate those predictions effectively.

The most valuable auxiliary evidence in industrial inspection often appears in a different situation: the main detector produces no candidate for a true defect. That residual cannot be identified through cross-detector agreement alone. At the same time, accepting every auxiliary prediction can introduce duplicates, background-triggered false positives, and scores that are not directly comparable with the main stream. Symmetric coordinate fusion may also disturb boxes that were already reliable.

The central question is therefore:

> How can a system recover useful residual detections from a heterogeneous source while preserving reliable main-detector predictions and bounding the risk of auxiliary contamination?

## Framework

CCF operates on predictions from frozen detectors and does not require the component models to share an architecture, capacity, or training recipe.

<p align="center">
  <img src="assets/overview.png" width="100%" alt="Conceptual workflow of Complementarity-Driven Cross-Detector Fusion">
</p>

The framework separates development-time selection from test-time inference:

1. **Validation evidence.** Directional recovery and candidate risk are measured on validation predictions from frozen detector sources.
2. **Finite configuration selection.** The target scope and fusion configuration are selected without using holdout labels.
3. **Configuration locking.** The selected configuration is fixed before final evaluation and deployment replay.
4. **Protected inference.** Reliable non-target predictions follow the main stream unchanged.
5. **Controlled target recovery.** Only target-class candidates enter source-aware ranking, screening, and target-restricted suppression before semantic merging.

The manuscript calls its validation selection procedure **Validation-guided Target-Recovery Objective Search (V-TROS)**. It evaluates a finite set of configurations, balances target recovery with false-positive burden and output size, and fixes the chosen configuration for testing. A finite search establishes the best candidate within the evaluated set; it does not establish a global optimum over all possible configurations.

The common core processes target candidates through source-specific score transformations and class-wise suppression with a quota. These transformed scores express ranking priorities, not calibrated probabilities of correctness. Non-target main predictions bypass that processing. The complete study also considers additional target-stream reliability processing for the array-inspection setting; the educational demo implements only the common core.

The primary experiments' operating configurations, fitted reliability models, candidate streams, and result tables are reserved for the research release. The exploratory figures below retain their own historical parameter annotations; those settings are not the manuscript's primary comparison configurations.

## Validation-grid example

<p align="center">
  <img src="assets/measured_exploratory_surfaces_900dpi.png" width="100%" alt="Original exploratory measured validation surfaces for SSGD, CPS2D, and OA-DET; each profiles 840 configurations into 35 displayed nodes">
</p>

*Original exploratory validation surfaces for SSGD, CPS2D, and OA-DET. Each panel profiles 840 evaluated configurations into 35 displayed nodes by maximizing over auxiliary gain and target quota. Height is the validation-objective difference relative to the main detector. Stars mark configurations selected within these historical grids, not the operating points of the current manuscript.*

The original figure is available as a [900 dpi PNG](assets/measured_exploratory_surfaces_900dpi.png) and a [vector PDF](assets/measured_exploratory_surfaces.pdf). Its numerical annotations are retained unchanged. These exploratory grids are **not the configurations used for the manuscript's primary comparisons**, and the selected points do not establish optimality of the manuscript's operating points. The surfaces summarize finite searches rather than a chronological optimization trajectory.

The [case study](demos/vtros_case/README.md) also provides a normalized, reproducible visualization of a separate measured SSGD slice. That later slice fixes the non-plotted parameters and evaluates 840 distinct two-dimensional coordinates; it is different from the 35-node max-projected surfaces above.

<details>
<summary>View the normalized, reproducible example</summary>

<p align="center">
  <img src="demos/vtros_case/validation_landscape.png" width="85%" alt="Separate measured SSGD slice with 840 evaluated nodes and normalized axes">
</p>

All 840 nodes are measured. Axes and objective differences are normalized; the surface connects evaluated nodes without synthesizing additional responses.

</details>

The measured grids and the fictional detector boxes in the quick-start demo are distinct materials. Running the demo does not regenerate either measured validation grid.

To regenerate the normalized single-surface example:

```bash
python -m pip install -r demos/vtros_case/requirements.txt
python demos/vtros_case/plot.py
```

The script creates a 900 dpi PNG and a vector PDF. See the case-study guide for the optional Times New Roman font setting.

## Method principles

- **Pairwise complementarity:** evaluate the incremental value of a particular detector pair rather than assuming that all ensemble members are interchangeable.
- **Directional recovery:** distinguish what the auxiliary detector recovers from what the main detector recovers in the reverse direction.
- **Protected-main behavior:** retain predictions outside the selected fusion scope instead of rewriting the complete output set.
- **Source-aware handling:** account for different candidate and confidence distributions across heterogeneous detectors.
- **Bounded intervention:** constrain auxiliary admission so that missed-defect recovery is accompanied by an auditable false-alarm risk.
- **Frozen detector weights:** perform fusion after training without joint optimization of the component networks.
- **Validation-only selection:** select and lock the operating configuration before holdout evaluation.
- **Deployment-oriented execution:** keep offline configuration search separate from the online fusion operator.

## Evidence framework

The experimental design is organized to explain not only whether fusion improves a headline metric, but also where the change comes from. The study includes:

- native single-detector comparisons and pairwise complementarity screening;
- comparisons with representative suppression-, clustering-, calibration-, and aggregation-based fusion operators;
- independent functional ablations in addition to cumulative execution traces;
- decomposition of recovered ground-truth instances and newly introduced false positives;
- hallucination-suppression diagnostics for auxiliary-only background responses;
- repeated bootstrap analysis for the principal accuracy differences;
- fusion-operator cost, end-to-end throughput, memory demand, and deployment replay.

Numerical results are intentionally omitted from this public landing page. The corresponding tables, locked configurations, and machine-readable outputs will accompany the formal paper and reproducibility release.

## Evaluation perspective

Standard average precision remains the primary basis for detector comparison. CCF does not replace the established AP protocol. The study supplements it with recovery, preservation, false-alarm, and computational analyses so that an aggregate gain can be traced to a concrete mechanism.

For elongated, curved, or fragmented defects, horizontal bounding-box matching can also respond strongly to box width, center displacement, and annotation granularity. The manuscript therefore uses separate localization diagnostics and controlled perturbation tests to distinguish physical defect coverage from representation-sensitive overlap effects. These diagnostics explain standard results; they do not retroactively alter the locked predictions or substitute for AP.

## Experimental scope and data provenance

The study covers three representative electronic-manufacturing inspection regimes:

| Inspection regime | Dataset used in the study | Availability | Representative challenge |
|---|---|---|---|
| Exposed glass-surface inspection | **SSGD (public)** | [ICASSP 2023 paper](https://doi.org/10.1109/ICASSP49357.2023.10096682) · [official repository](https://github.com/VincentHancoder/SSGD) | elongated and shape-sensitive surface defects |
| Structured package-substrate inspection | **CPS2D subset (public)** | [ICCV 2025 paper](https://openaccess.thecvf.com/content/ICCV2025/html/Yu_Anomaly_Detection_of_Integrated_Circuits_Package_Substrates_Using_the_Large_ICCV_2025_paper.html) · [official repository](https://github.com/Bingyang0410/CPS2D-AD) | defect/background similarity in repetitive substrate structures |
| Dense OLED core-array inspection | **OA-DET (release planned)** | dataset card and release materials are in preparation | small, sparse, and condition-dependent defects in highly regular arrays |

The datasets represent different inspection regimes; they are not presented as consecutive production stages of one device.

### SSGD

SSGD was introduced in *SSGD: A Smartphone Screen Glass Dataset for Defect Detection* at ICASSP 2023. The study uses the LB101 and LB201 screen-glass data. Refer to the authors' official repository for access terms and source documentation.

### CPS2D

CPS2D-AD was introduced in *Anomaly Detection of Integrated Circuits Package Substrates Using the Large Vision Model SAIC: Dataset Construction, Methodology, and Application* at ICCV 2025. In this project, **CPS2D** refers specifically to the public ceramic package-substrate subset distributed through the authors' repository; it does not imply access to every sample described for the complete collection.

### OA-DET

OA-DET is the organic light-emitting diode (OLED) array defect dataset used in this study. Its images and annotations are not currently public. Release is planned upon publication, subject to completion of data-sharing authorization with the industrial data provider. Planned materials include class definitions, horizontal bounding-box annotations, acquisition-condition notes, split documentation, integrity checks, and access terms. Availability will be announced here after authorization is complete.

External datasets remain subject to their original licenses and access conditions. This repository does not redistribute SSGD or CPS2D-AD; the links above point to the respective authors' project pages.

## Intended use and scope

This project is intended for research on:

- industrial defect detection and automated optical inspection;
- prediction-level fusion of heterogeneous object detectors;
- pairwise and asymmetric detector complementarity;
- controlled missed-defect recovery under changing visual conditions;
- joint reporting of accuracy, false-alarm risk, robustness, and deployment cost.

CCF is not proposed as a replacement for detector training, task-specific architecture design, or standardized evaluation. It addresses the narrower post-training question of how to use heterogeneous prediction sources in a selective and auditable way when their errors are not identical.

## Release roadmap

### Available now

- project motivation and scope;
- inspection-regime and conceptual workflow figures;
- public-dataset provenance and source links;
- current release-status information;
- a dependency-free educational CCF demo with English comments;
- a normalized measured validation-grid case and reproducible plotting script;
- the original measured three-panel figure, displayed directly on this page.

### Planned method release

- modular CCF inference implementation;
- validation-only configuration-selection workflow;
- environment and dependency specifications;
- research configurations and detector-to-evaluation examples.

### Planned reproducibility release

- locked configurations and provenance receipts;
- evaluation, diagnostic, ablation, and bootstrap scripts;
- dataset preparation instructions where redistribution permits;
- eligible checkpoints or verified download instructions;
- expected outputs and checksum-bearing manifests;
- OA-DET documentation and release information.

Release contents remain subject to dataset, detector, and pretrained-weight redistribution terms.

## Release status

| Material | Status |
|---|---|
| Project overview and research scope | Available |
| Public-dataset references | Available |
| Educational common-core demo | Available; fictional inputs and teaching settings |
| Measured validation-grid visualization | Available; original exploratory surfaces and a separate normalized case |
| Research CCF inference implementation | Planned upon publication |
| Configuration-selection workflow | In preparation |
| Evaluation and diagnostic scripts | In preparation |
| Locked configurations and reproducibility receipts | In preparation |
| Checkpoints or download instructions | Under redistribution review |
| OA-DET data and documentation | Planned upon publication, subject to data-sharing authorization |

## Code and reproducibility

The full research code and reproducibility materials are planned for release upon publication. The preview demo is independently runnable, but it is not the complete research implementation and does not reproduce the paper's tables. No study checkpoints, raw validation candidates, private annotations, or primary-comparison operating configuration files are included in this preview. The original measured figure retains its historical settings and annotations.

## Repository guide

```text
CCF-Cross-Detector-Fusion/
├── README.md
├── assets/                    # Inspection, framework, and measured surface figures
└── demos/
    ├── README.md              # Educational demo guide
    ├── ccf_demo.py            # Standalone common-core example
    └── vtros_case/            # Validation visualization examples
        ├── README.md
        ├── grid_normalized.csv
        ├── plot.py
        ├── requirements.txt
        ├── validation_landscape.png
        └── validation_landscape.pdf
```

## Team / Contributors

| Member | GitHub |
|---|---|
| <a href="https://github.com/ziqianhang-oss"><img src="https://github.com/ziqianhang-oss.png?size=96" width="48" height="48" alt="ziqianhang-oss avatar"></a> **ziqianhang-oss** | [@ziqianhang-oss](https://github.com/ziqianhang-oss) |
| <a href="https://github.com/jm200485050549-hub"><img src="https://github.com/jm200485050549-hub.png?size=96" width="48" height="48" alt="jm200485050549-hub avatar"></a> **jm200485050549-hub** | [@jm200485050549-hub](https://github.com/jm200485050549-hub) |
| <a href="https://github.com/EntropyG"><img src="https://github.com/EntropyG.png?size=96" width="48" height="48" alt="EntropyG avatar"></a> **EntropyG** | [@EntropyG](https://github.com/EntropyG) |
| <a href="https://github.com/ime-alt"><img src="https://github.com/ime-alt.png?size=96" width="48" height="48" alt="ime-alt avatar"></a> **ime-alt** | [@ime-alt](https://github.com/ime-alt) |

## Questions and feedback

Please use [GitHub Issues](https://github.com/ziqianhang-oss/CCF-Cross-Detector-Fusion/issues) for questions about the preview or reports of reproducibility problems with the demo. Include your Python version, the command you ran, and the error message. Do not attach private production images or credentials. Questions about SSGD and CPS2D access should be directed to their original providers.

## Citation

Citation information will be added upon publication.
