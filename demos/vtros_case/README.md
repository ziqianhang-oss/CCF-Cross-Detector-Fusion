# Exploring a validation surface

We vary the auxiliary score threshold and the non-maximum suppression (NMS) threshold on SSGD while holding all other settings fixed. The surface shows all 840 measured pairs (24 × 35) from the [normalized grid](grid_normalized.csv).

[![SSGD validation surface with the best sampled point marked by a star](validation_landscape.png)](validation_landscape.pdf)

The zero plane represents the main detector. Points above it improve on the main detector’s objective; points below it fall short. The star marks the best sampled pair in this example.

## Recreate the plot

From the repository root:

```bash
python -m pip install -r demos/vtros_case/requirements.txt
python demos/vtros_case/plot.py
```

To select a local font, pass `--font /path/to/Times.ttf` to the plotting script.

## Read the grid

- `nms_position`: `(tau - min(tau)) / (max(tau) - min(tau))`.
- `aux_log_position`: `(log10(Ca) - min(log10(Ca))) / (max(log10(Ca)) - min(log10(Ca)))`.
- `relative_objective`: `(J - J_main) / max(abs(J - J_main))`, using one positive scale for the whole displayed grid.

Normalization preserves the ranking and the sign of each difference. The vertical axis shows a relative objective difference, not a percentage change in average precision.

The [three-dataset figure](../../README.md#validation-grid-example) uses a different design: each panel shows 35 threshold pairs, taking the best of six gains and four quotas at each pair. Both examples illustrate the search rather than the paper’s final settings.
