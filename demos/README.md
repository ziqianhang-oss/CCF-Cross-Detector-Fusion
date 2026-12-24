# CCF fusion demo

[Project figures](../assets/README.md)

Run the example from the repository root with Python 3.10 or later. It uses fictional boxes and requires only the standard library.

```bash
python demos/ccf_demo.py
```

## Follow the detections

Class 0 is the target. The auxiliary detector calls it class 7, so the demo maps `7 → 0` before fusion.

| Input | Decision |
|---|---|
| Main, class 1 | Keep the original box, label, and score. |
| Main, class 0 | Keep the higher-ranked box in an overlapping pair. |
| Auxiliary, class 7 | Suppress the duplicate, retain a new box, and filter a low-scoring response. |
| Auxiliary, class 9 | Ignore the unmapped class. |

The script prints the three retained detections and checks that mapping, suppression, tie-breaking, and the target quota behave as expected.

## Try another pair

Pass two lists of `Detection` records to [`fuse`](ccf_demo.py). Use `(x1, y1, x2, y2)` coordinates in the same image, a class ID, a score in [0, 1], a source (`main` or `aux`), and a unique index within each source.

The demo applies thresholds to the original scores. It then ranks target boxes by `min(1, gain × score^exponent)`, with separate settings for each source. These are ranking scores, not probabilities. Try setting `target_quota=1` in a separate call to see which target survives.

This example uses fixed teaching settings. The [validation example](vtros_case/README.md) illustrates the search on a separate measured grid.
