#!/usr/bin/env python3
"""Render released measured grid values; no simulated response or fitted peak.

The CSV contains a normalized exploratory validation slice, not paper settings.
All faces connect evaluated nodes directly. No smoothing or upsampling is used.
"""

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D
import numpy as np


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--font", type=Path, help="Optional local Times New Roman TTF file.")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    if args.font:
        font_manager.fontManager.addfont(str(args.font))
        family = font_manager.FontProperties(fname=str(args.font)).get_name()
    else:
        family = "serif"
    plt.rcParams.update({
        "font.family": family,
        "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
        "mathtext.fontset": "stix", "font.size": 10, "pdf.fonttype": 42,
    })
    rows = np.genfromtxt(root / "grid_normalized.csv", delimiter=",", names=True)
    xs = np.unique(rows["nms_position"])
    ys = np.unique(rows["aux_log_position"])
    if len(rows) != 840 or len(xs) * len(ys) != len(rows):
        raise ValueError("Expected the complete 24 x 35 measured grid.")
    z = np.full((len(ys), len(xs)), np.nan)
    for row in rows:
        iy = np.searchsorted(ys, row["aux_log_position"])
        ix = np.searchsorted(xs, row["nms_position"])
        if not np.isnan(z[iy, ix]):
            raise ValueError("Duplicate measured coordinate.")
        z[iy, ix] = row["relative_objective"]
    if not np.isfinite(z).all():
        raise ValueError("Missing or nonfinite measured response.")
    x, y = np.meshgrid(xs, ys)
    cmap = LinearSegmentedColormap.from_list(
        "ccf", ["#274C9B", "#7255B2", "#35A4BA", "#5DBB93", "#D7DC70", "#F2AE61"]
    )
    fig = plt.figure(figsize=(6.8, 4.5), facecolor="white")
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    ax.view_init(elev=32, azim=-59)
    ax.set_box_aspect((1.35, 1.05, 0.72))
    ax.plot_surface(x, y, np.zeros_like(z), color="#BCC5CF", alpha=0.30, zorder=1)
    ax.plot_surface(x, y, z, rcount=len(ys), ccount=len(xs), cmap=cmap,
                    linewidth=0.25, edgecolor="#45546A", alpha=0.83, shade=False, zorder=3)
    ax.scatter(x.ravel(), y.ravel(), z.ravel(), s=2.8, c="#263B56",
               linewidths=0, depthshade=False, zorder=4)
    iy, ix = np.unravel_index(np.argmax(z), z.shape)
    ax.scatter([x[iy, ix]], [y[iy, ix]], [z[iy, ix]], marker="*", s=145,
               c="#FFE265", edgecolors="black", linewidths=0.7, depthshade=False, zorder=9)
    ax.set_xlabel("NMS threshold position", labelpad=7)
    ax.set_ylabel("Aux. threshold position (log)", labelpad=9)
    ax.set_zlabel(r"Relative $\Delta J_{val}$", labelpad=7)
    ax.set_xticks([0, 0.5, 1])
    ax.set_yticks([0, 0.5, 1])
    ax.set_zticks([-1, -0.5, 0, 0.5, 1])
    ax.tick_params(labelsize=9, pad=1)
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.pane.set_facecolor((1, 1, 1, 0))
        axis._axinfo["grid"]["color"] = (0.65, 0.69, 0.74, 0.35)
    fig.legend(handles=[
        Line2D([], [], marker="o", color="#263B56", linestyle="none", markersize=3,
               label="840 evaluated nodes"),
        Line2D([], [], marker="*", color="#FFE265", markeredgecolor="black", linestyle="none",
               markersize=10, label="Sampled maximum"),
        Line2D([], [], color="#9CA8B5", linewidth=3, label="Main reference (zero)"),
    ], loc="lower center", ncol=3, frameon=False, fontsize=9, bbox_to_anchor=(0.5, 0.018))
    fig.subplots_adjust(left=0.025, right=0.91, bottom=0.14, top=0.98)
    for suffix in ("png", "pdf"):
        path = root / f"validation_landscape.{suffix}"
        fig.savefig(path, dpi=900, bbox_inches="tight", pad_inches=0.035)
        print(path)
    plt.close(fig)


if __name__ == "__main__":
    main()
