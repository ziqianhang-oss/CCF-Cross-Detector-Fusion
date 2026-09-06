# CCF: Complementarity-Driven Cross-Detector Fusion

Official project repository for the manuscript:

**CCF: Complementarity-Driven Cross-Detector Fusion for Defect Detection in Electronics Manufacturing**

> This repository currently serves as the public project page. Code, configurations, and reproducibility materials are being prepared for a staged release.

## Overview

Automated optical inspection in electronics manufacturing spans markedly different visual regimes, from exposed glass surfaces and structured package substrates to densely patterned core arrays. These settings do not form a single detection problem with a steadily increasing level of difficulty. As defect morphology, characteristic scale, background regularity, image resolution, and acquisition conditions change, the dominant source of detector error changes as well.

This creates an important practical pattern: detector rankings vary across inspection regimes, and their failure sets overlap only partially. A detector that is weaker on aggregate can still recover a valuable subset of defects missed by a stronger model. The reverse contribution is not necessarily equal. Complementarity is therefore **pair-specific, class-conditional, and directional**, rather than a symmetric voting relationship.

CCF addresses this setting as a post-training fusion problem. It preserves the reliable output of a designated main detector and selectively admits validated residual evidence from a heterogeneous auxiliary source. The goal is controlled missed-defect recovery—not indiscriminate prediction aggregation.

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

The detailed objective, search space, parameterization, and dataset-specific configurations are intentionally reserved for the manuscript and reproducibility package.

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

SSGD was introduced in *SSGD: A Smartphone Screen Glass Dataset for Defect Detection* at ICASSP 2023. The public dataset contains 2,504 annotated screen-glass images spanning seven defect categories. This project follows the dataset released by its authors and refers users to the official repository for access terms and source documentation.

### CPS2D

CPS2D-AD was introduced in *Anomaly Detection of Integrated Circuits Package Substrates Using the Large Vision Model SAIC: Dataset Construction, Methodology, and Application* at ICCV 2025. In this project, **CPS2D** refers specifically to the public subset distributed through the authors' repository; it does not imply access to every sample described for the complete collection.

### OA-DET

OA-DET is the dense OLED-array defect dataset used in this study. Its images and annotations are not yet public. A future release is planned to include a dataset card, class definitions, acquisition-condition notes, annotation and split documentation, integrity checks, and applicable access or redistribution terms. The final release scope and schedule will be announced after the associated documentation and permissions are complete.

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
- current release-status information.

### Planned method release

- modular CCF inference implementation;
- validation-only configuration-selection workflow;
- environment and dependency specifications;
- example configurations and a minimal end-to-end demonstration.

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
| CCF inference implementation | In preparation |
| Configuration-selection workflow | In preparation |
| Evaluation and diagnostic scripts | In preparation |
| Locked configurations and reproducibility receipts | In preparation |
| Checkpoints or download instructions | Under redistribution review |
| OA-DET dataset card and release information | Planned |

## Code and reproducibility

Code and reproducibility materials will be released progressively. Until they are published, this repository should be treated as a project description rather than a complete software distribution.

## Citation

Citation information will be added upon publication.
