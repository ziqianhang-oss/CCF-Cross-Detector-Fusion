# Exploring a validation surface

We vary the auxiliary score threshold and the non-maximum suppression (NMS) threshold on SSGD while holding all other settings fixed. The surface shows all 840 measured pairs (24 × 35) from the [normalized grid](grid_normalized.csv).

![SSGD validation surface with the best sampled point marked by a star](validation_landscape.png)

The zero plane represents the main detector. Points above it improve on the main detector’s objective; points below it fall short. The star marks the best sampled pair in this example.

## Recreate the plot

From the repository root:

```bash
python -m pip install -r demos/vtros_case/requirements.txt
python demos/vtros_case/plot.py
```

The script saves `validation_landscape.png` next to the CSV. To use a local font, pass `--font /path/to/Times.ttf` to the script.

The [three-dataset overview](../../README.md#validation-grid-example) shows a separate exploratory search.
