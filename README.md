# CCF: Complementarity-Driven Cross-Detector Fusion

Official project repository for the manuscript:

**CCF: Complementarity-Driven Cross-Detector Fusion for Defect Detection in Electronics Manufacturing**

> This repository currently serves as the project landing page. The source code and reproducibility materials are being prepared and will be released progressively.

## Project at a glance

CCF studies how heterogeneous object detectors can be combined more reliably for automated optical inspection in electronics manufacturing. The project is motivated by three practical observations:

- inspection conditions change substantially across manufacturing regimes;
- detector rankings do not remain fixed when defect morphology and background structure change;
- a globally weaker detector may still recover difficult cases missed by a stronger detector.

Instead of treating every detector as an interchangeable voting source, CCF views fusion as a controlled use of complementary residual evidence. The objective is to retain the stable behavior of a designated main detector while selectively benefiting from non-redundant information provided by another detector.

## Motivation: inspection changes, and failure modes change with it

Automated optical inspection spans a broad range of electronic-manufacturing targets, including exposed glass surfaces, structured package substrates, and densely patterned core arrays. These are distinct inspection regimes rather than consecutive stages of a single product line. Moving across them changes more than the visual appearance of defects.

Defect salience and characteristic scale may decrease, repetitive background structures may become more dominant, and imaging resolution or illumination may vary across production conditions. Elongated surface damage, pattern-like substrate defects, and sparse anomalies in dense arrays therefore impose different requirements on localization, feature representation, and confidence estimation.

<p align="center">
  <img src="assets/inspection_regimes.png" width="100%" alt="Progression of electronic-manufacturing inspection regimes">
</p>

*Representative regimes considered in this study: exposed surfaces, structured package substrates, and dense core arrays.*

These regimes should not be interpreted as one static detection problem with a single difficulty scale. They induce qualitatively different error patterns. A detector that is effective for salient surface damage may become more vulnerable to periodic background interference, while another architecture may respond better to a subset of small, sparse, or directional defects.

This means that aggregate model rankings tell only part of the story. Two detectors can have similar overall accuracy but different miss sets; conversely, a detector with lower aggregate performance may still provide unique correct predictions on cases where the preferred detector fails. The useful relationship is therefore pair-dependent, condition-dependent, and directional.

## Why conventional fusion is not always sufficient

Many established post-processing and ensemble strategies are designed for redundant observations: multiple sources detect approximately the same object, and the fusion rule suppresses duplicates, propagates confidence, clusters overlapping boxes, or averages coordinates.

Industrial defect inspection often presents a different situation. The most valuable auxiliary prediction may occur where the main detector produced no candidate at all. Such a prediction cannot be identified solely through agreement with the main stream. At the same time, accepting the entire auxiliary output may introduce background responses, duplicate detections, or poorly aligned confidence scores. Symmetric fusion may also alter predictions that were already reliable.

The practical question is therefore:

> How can a system recover useful missed-defect evidence from a heterogeneous detector while keeping the intervention bounded and preserving reliable existing predictions?

CCF is developed around this controlled-recovery perspective.

## Conceptual workflow

CCF operates after the component detectors have produced their predictions. It does not require the participating detectors to share an architecture, parameter scale, or training recipe.

<p align="center">
  <img src="assets/overview.png" width="100%" alt="Text-only overview of the CCF workflow">
</p>

At a conceptual level, the framework contains four ideas:

1. **Heterogeneous detector roles.** One detector provides the stable prediction base, while another provides potential complementary evidence.
2. **Protected prediction flow.** Predictions outside the selected fusion scope retain the behavior of the main stream.
3. **Controlled residual integration.** Candidate intervention is restricted to the intended detection scope and subjected to bounded decision rules.
4. **Validation-locked deployment.** Detector pairing and configuration selection are completed before holdout evaluation, after which the selected configuration is applied unchanged.

This public overview intentionally remains at the conceptual level. The mathematical objective, detailed parameterization, selection space, implementation choices, and dataset-specific configurations will be described in the manuscript and released with the reproducibility package.

## Research questions

The project investigates several questions relevant to detector fusion and industrial inspection:

- How should directional complementarity between a pair of detectors be measured?
- When is an auxiliary prediction a useful residual rather than additional noise?
- How can reliable main-detector behavior be preserved while recovering missed targets?
- Can one fusion principle remain useful across inspection regimes with different morphology and background structure?
- How should recovery, false-alarm risk, localization behavior, and runtime cost be reported together?
- How can configuration selection be separated cleanly from final holdout evaluation?

These questions define the evidence chain of the study without assuming that a single detector pair or fixed heuristic is universally optimal.

## Design goals

CCF is guided by the following design goals:

- **Complementarity-aware:** emphasize non-overlapping useful evidence instead of detector voting alone.
- **Preservation-oriented:** avoid unnecessary modification of stable predictions.
- **Source-aware:** acknowledge that heterogeneous detectors can produce differently distributed scores and candidates.
- **Risk-controlled:** constrain auxiliary intervention and make false-alarm behavior auditable.
- **Architecture-agnostic:** support detector pairs with different model families and capacities.
- **Post-training:** operate on frozen prediction streams without requiring joint retraining.
- **Validation-disciplined:** lock selection decisions before final holdout evaluation.
- **Deployment-conscious:** keep offline selection separate from the online inference path.
- **Reproducible:** retain configuration, split, seed, and provenance information needed for later verification.

## Experimental scope and dataset provenance

The study covers three representative electronic-manufacturing inspection regimes:

| Inspection regime | Dataset used in the study | Availability | Representative challenge |
|---|---|---|---|
| Exposed glass-surface inspection | **SSGD (public)** | [ICASSP 2023 paper](https://doi.org/10.1109/ICASSP49357.2023.10096682) · [official repository](https://github.com/VincentHancoder/SSGD) | elongated and shape-sensitive surface defects |
| Structured package-substrate inspection | **CPS2D subset (public)** | [ICCV 2025 paper](https://openaccess.thecvf.com/content/ICCV2025/html/Yu_Anomaly_Detection_of_Integrated_Circuits_Package_Substrates_Using_the_Large_ICCV_2025_paper.html) · [official repository](https://github.com/Bingyang0410/CPS2D-AD) | defect/background similarity in repetitive substrate structures |
| Dense OLED core-array inspection | **OA-DET (release planned)** | dataset documentation and release materials are being prepared | small, sparse, and condition-dependent defects in highly regular arrays |

The three regimes are used to examine whether the underlying complementarity argument remains meaningful as defect appearance, target scale, structural background, and imaging conditions change. They are not presented as consecutive stages of one product line, but as representative inspection regimes with progressively different visual structures.

SSGD was introduced in *SSGD: A Smartphone Screen Glass Dataset for Defect Detection* at ICASSP 2023. It provides 2,504 annotated screen-glass images spanning seven defect categories. This project uses the public dataset made available by its authors and refers readers to the original repository for access conditions and the authors' recommended evaluation guidance.

CPS2D-AD was introduced in *Anomaly Detection of Integrated Circuits Package Substrates Using the Large Vision Model SAIC: Dataset Construction, Methodology, and Application* at ICCV 2025. To keep the manuscript terminology consistent with the material actually available for this study, **CPS2D** denotes only the public subset obtained through the authors' repository; it does not imply use of every sample described for the complete CPS2D-AD collection.

OA-DET is the OLED-array inspection dataset used in this work. Its public release is planned. The release package is expected to include a dataset card, class definitions, acquisition-condition notes, annotation and split documentation, integrity checks, and redistribution terms. The exact release scope and timing will be announced after the associated documentation and permissions have been finalized.

The external datasets remain governed by their original licenses and access conditions. This repository does not redistribute SSGD or CPS2D-AD; the links above point to the respective authors' project pages.

Dataset access, preprocessing, split construction, and redistribution information will be documented separately in the formal reproducibility release.

## Evaluation perspective

Standard AP-based evaluation remains the primary basis for detector comparison. The study additionally records evidence related to target recovery, prediction preservation, false-alarm behavior, and computational cost. For defect representations that are especially sensitive to horizontal bounding-box width or fragmentation, complementary localization diagnostics are used to clarify the source of an apparent gain or degradation.

These analyses are intended to supplement standardized metrics rather than replace them. Configuration selection and final evaluation are kept separate, and diagnostic analysis does not retroactively modify the locked prediction outputs.

No provisional headline values are included on this landing page while the remaining consistency and robustness checks are in progress.

## Intended use

This repository is intended for researchers and engineers working on:

- industrial defect detection and automated optical inspection;
- object-detector ensembles and prediction-level fusion;
- complementarity analysis between heterogeneous models;
- reliable deployment under changing visual conditions;
- evaluation of recovery, preservation, and false-alarm trade-offs.

CCF is not introduced as a replacement for detector training, dataset-specific model design, or standardized evaluation. It addresses the narrower post-training problem of using heterogeneous prediction sources in a controlled and auditable manner.

## Repository roadmap

The repository will be expanded in stages after internal consistency checks are completed.

### Current landing page

- project motivation and scope;
- representative inspection-regime figure;
- high-level CCF workflow;
- release-status statement.

### Planned method release

- modular CCF inference implementation;
- validation-only configuration-selection workflow;
- environment and dependency specifications;
- example configuration files;
- a minimal end-to-end demonstration.

### Planned reproducibility release

- locked configurations and provenance receipts;
- evaluation and diagnostic scripts;
- dataset preparation instructions where redistribution permits;
- eligible checkpoints or verified download instructions;
- expected outputs and checksum-bearing manifests.

The exact release contents may depend on dataset, detector, and pretrained-weight redistribution terms.

## Release status

| Material | Status |
|---|---|
| Project overview and research scope | Available |
| CCF inference implementation | In preparation |
| Configuration-selection workflow | In preparation |
| Evaluation and diagnostic scripts | In preparation |
| Locked configurations and reproducibility receipts | In preparation |
| Checkpoints or download instructions | Under redistribution review |
| OA-DET dataset card and release information | In preparation |

## Code and reproducibility

Code and reproducibility materials will be released progressively. Until those materials are published, this repository should be treated as a project description rather than a complete software release.

## Citation

Citation information will be added upon publication.
