# Measured validation-grid visualization

The repository also includes the original measured three-panel figure in `assets`: [PNG](../../assets/measured_exploratory_surfaces_900dpi.png) · [PDF](../../assets/measured_exploratory_surfaces.pdf). Each panel evaluates five auxiliary thresholds × seven NMS thresholds × six auxiliary gains × four quotas, then maximizes over gain and quota to obtain 35 displayed profile nodes. Neighboring nodes may therefore use different gains and quotas. Its historical annotations refer to those exploratory grids, not the manuscript's primary comparison configurations. The full historical evaluation inputs are not included in this preview.

This page documents the separate normalized single-surface example. Its 840 displayed nodes must not be confused with the 35-node profiles in the original measured figure.

This standalone case shows how to visualize a finite validation search as a three-dimensional surface. It uses **840 measured evaluations**, arranged as 24 auxiliary-threshold coordinates by 35 target-NMS coordinates. Every CSV row corresponds to an evaluated configuration. The surface connects those nodes directly; no artificial response function, smoothing, or peak fitting is used.

![Measured validation landscape](validation_landscape.png)

## What the figure represents

The source is a completed exploratory SSGD validation replay with frozen candidate streams. Only the auxiliary admission threshold and target NMS threshold vary; the target scope and other operator settings are held fixed. This is a two-dimensional slice of an exploratory objective, not a joint search over all CCF parameters.

**This case was not used to select the manuscript's primary comparison configuration.** Its sampled maximum differs from the manuscript operating point. The star marks the best evaluated point in this example only; it must not be cited as evidence of paper-configuration optimality or as a reproduction of a reported accuracy result. The figure does not show a chronological optimization trajectory.

The CSV exposes normalized grid coordinates and aggregate response only. It contains no image identifiers, annotations, individual predictions, detector weights, absolute parameter endpoints, or paper result tables.

## Normalization

- `nms_position`: `(tau - min(tau)) / (max(tau) - min(tau))`.
- `aux_log_position`: `(log10(Ca) - min(log10(Ca))) / (max(log10(Ca)) - min(log10(Ca)))`.
- `relative_objective`: `(J - J_main) / max(abs(J - J_main))`, using one positive scale for the whole displayed grid.

These transformations preserve parameter ordering and objective ranking. A zero response still means equality with the main-detector objective; its sign is preserved. Heights are relative objective differences, not AP values, percentage improvements, or probabilities. The released normalization is intended for visualization and does not reveal absolute operating configurations.

## Regenerate

From the repository root:

```bash
python -m pip install -r demos/vtros_case/requirements.txt
python demos/vtros_case/plot.py
```

Outputs are `validation_landscape.png` (900 dpi, tight bounds) and `validation_landscape.pdf` (vector). The published figure uses Times New Roman. To use a locally licensed copy when regenerating:

```bash
python demos/vtros_case/plot.py --font /path/to/Times.ttf
```

Without that option the script uses installed serif fonts, preferring Times New Roman. Font files are not redistributed. Minor rendering differences across Matplotlib versions and font installations are expected; CSV values are unchanged.

## Scope of reproducibility

The plotting script reproduces the visualization from the released aggregate grid. It does not run detector inference, compute the underlying validation objective, search the full paper configuration space, or reproduce the manuscript's experiments. Those workflows belong to the planned research release.

The neighboring [CCF demo](../README.md) uses fictional detector boxes and is independent of this measured grid.
