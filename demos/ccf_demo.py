#!/usr/bin/env python3
"""Educational CCF common core; fictional inputs, not paper configurations.

Run with Python 3.10+; only the standard library is required.
All boxes use the same image coordinate system and xyxy format.
This example starts after detector inference and source-level postprocessing.
"""

from dataclasses import asdict, dataclass, replace
import json
import math


@dataclass(frozen=True)
class Detection:
    box: tuple[float, float, float, float]
    class_id: int
    score: float
    source: str
    index: int


@dataclass(frozen=True)
class Config:
    # Hand-chosen teaching values; these are not manuscript operating points.
    main_threshold: float = 0.15
    aux_threshold: float = 0.25
    main_exponent: float = 1.0
    main_gain: float = 1.0
    aux_exponent: float = 0.8
    aux_gain: float = 0.9
    nms_iou: float = 0.5
    target_quota: int = 3


def iou(a: Detection, b: Detection) -> float:
    """Intersection over union for continuous xyxy boxes (no '+1' convention)."""
    ax1, ay1, ax2, ay2 = a.box
    bx1, by1, bx2, by2 = b.box
    intersection = max(0.0, min(ax2, bx2) - max(ax1, bx1)) * max(
        0.0, min(ay2, by2) - max(ay1, by1)
    )
    union = (ax2 - ax1) * (ay2 - ay1) + (bx2 - bx1) * (by2 - by1) - intersection
    return intersection / union if union > 0 else 0.0


def rank_key(p: Detection) -> tuple:
    # Explicit tie-breaking, including ties created by score clipping.
    return (-p.score, 0 if p.source == "main" else 1, p.index)


def validate(main: list[Detection], aux: list[Detection], config: Config) -> None:
    for source, predictions in (("main", main), ("aux", aux)):
        indices = set()
        for p in predictions:
            if p.source != source or p.index in indices:
                raise ValueError("Each stream needs matching source names and unique indices.")
            indices.add(p.index)
            if len(p.box) != 4 or not all(math.isfinite(v) for v in (*p.box, p.score)):
                raise ValueError("Boxes and scores must be finite.")
            x1, y1, x2, y2 = p.box
            if not (0 <= x1 < x2 and 0 <= y1 < y2 and 0 <= p.score <= 1):
                raise ValueError("Expected valid nonnegative xyxy boxes and scores in [0, 1].")
    for value in (config.main_threshold, config.aux_threshold, config.nms_iou):
        if not math.isfinite(value) or not 0 <= value <= 1:
            raise ValueError("Thresholds must be in [0, 1].")
    for value in (config.main_exponent, config.aux_exponent, config.main_gain, config.aux_gain):
        if not math.isfinite(value) or value <= 0:
            raise ValueError("Score exponents and gains must be finite and positive.")
    if type(config.target_quota) is not int or config.target_quota < 1:
        raise ValueError("The target quota must be a positive integer.")


def fuse(
    main: list[Detection],
    aux: list[Detection],
    targets: set[int],
    aux_class_map: dict[int, int],
    config: Config,
) -> list[Detection]:
    """Fuse target candidates and preserve every non-target main prediction.

    Auxiliary labels must be explicitly mapped into the main label space.
    Thresholds are applied to original scores, before score transformation.
    Transformed scores are ranking values, not calibrated probabilities.
    """
    validate(main, aux, config)
    if not targets:
        raise ValueError("Specify at least one target class.")
    protected = [p for p in main if p.class_id not in targets]
    candidates = []
    for predictions, is_aux in ((main, False), (aux, True)):
        threshold = config.aux_threshold if is_aux else config.main_threshold
        exponent = config.aux_exponent if is_aux else config.main_exponent
        gain = config.aux_gain if is_aux else config.main_gain
        for p in predictions:
            label = aux_class_map.get(p.class_id) if is_aux else p.class_id
            if label not in targets or p.score < threshold:
                continue
            candidates.append(replace(p, class_id=label, score=min(1.0, gain * p.score**exponent)))

    retained = []
    for p in sorted(candidates, key=rank_key):
        if any(p.class_id == q.class_id and iou(p, q) > config.nms_iou for q in retained):
            continue
        retained.append(p)
        if len(retained) == config.target_quota:
            break
    # No final global NMS: that would interfere with the protected stream.
    return protected + retained


def example() -> tuple[list[Detection], list[Detection]]:
    # Class 0 is the illustrative target; class 1 is protected.
    main = [
        Detection((12, 16, 46, 54), 0, 0.82, "main", 0),
        Detection((76, 12, 104, 36), 1, 0.74, "main", 1),
    ]
    # A single-class auxiliary uses local class 7, mapped to main class 0.
    aux = [
        Detection((13, 17, 47, 55), 7, 0.76, "aux", 0),  # Duplicate target response.
        Detection((52, 58, 70, 92), 7, 0.64, "aux", 1),  # Candidate absent from main.
        Detection((105, 70, 118, 86), 7, 0.08, "aux", 2),  # Low-score background response.
        Detection((75, 11, 105, 37), 9, 0.96, "aux", 3),  # Outside the mapped scope.
    ]
    return main, aux


def self_check() -> None:
    """Check preservation, duplicate removal, mapping, ties, and quota behavior."""
    main, aux = example()
    cfg = Config()
    out = fuse(main, aux, {0}, {7: 0}, cfg)
    assert [p for p in out if p.class_id != 0] == [main[1]]
    assert {(p.source, p.index) for p in out} == {("main", 0), ("main", 1), ("aux", 1)}
    assert fuse(main, list(reversed(aux)), {0}, {7: 0}, cfg) == out
    limited = fuse(main, aux, {0}, {7: 0}, replace(cfg, target_quota=1))
    assert sum(p.class_id == 0 for p in limited) == 1
    saturated = fuse(main, aux, {0}, {7: 0}, replace(cfg, main_gain=10, aux_gain=10))
    assert [(p.source, p.index) for p in saturated if p.class_id == 0] == [("main", 0), ("aux", 1)]
    assert fuse(main, [], {0}, {}, cfg) == [main[1], main[0]]


if __name__ == "__main__":
    self_check()
    main_predictions, auxiliary_predictions = example()
    output = fuse(main_predictions, auxiliary_predictions, {0}, {7: 0}, Config())
    print("Educational CCF demo | fictional inputs | invariant checks passed")
    print(json.dumps([asdict(p) for p in output], indent=2))
