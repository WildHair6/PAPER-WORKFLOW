"""fig01: Feasible terminal time ratio vs actuator authority loss factor k.
Argument this figure makes: single-axis actuator degradation causes the
feasible terminal time bound to grow, and the growth is a smooth,
predictable function of k (not a step change) -- supports treating k as a
continuous re-planning input rather than a discrete fault-mode switch.

Input:  code/results/exp01_feasibility_scaling.csv (from exp01_feasibility_scaling.py)
Output: figures/output/fig01_feasibility_scaling.pdf (+ .svg, .png grayscale preview)
"""
import sys
import pathlib

SKILL_DIR = pathlib.Path(r"C:\Users\33592\.claude\skills\scipilot-figure-skill\scripts")
sys.path.insert(0, str(SKILL_DIR))

import pandas as pd
import matplotlib.pyplot as plt
from setup_style import setup_style
from export_figure import export_figure

setup_style(journal="ieee", lang="en")  # AIAA has no dedicated preset yet; IEEE single-column width is a close match

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
csv_path = REPO_ROOT / "code" / "results" / "exp01_feasibility_scaling.csv"
df = pd.read_csv(csv_path)

fig, ax = plt.subplots(figsize=(3.5, 2.625))

colorblind_blue = "#0072B2"
ax.plot(df["k"], df["ratio_to_healthy"], color=colorblind_blue, linewidth=1.6,
        marker="o", markersize=2.5, markevery=4, label=r"$T_{f,\min}^{\mathrm{fault}} / T_{f,\min}^{\mathrm{healthy}}$")

ax.set_xlabel(r"Actuator authority factor $k$")
ax.set_ylabel(r"Feasible time ratio")
ax.set_ylim(bottom=1.0)
ax.axhline(1.0, color="gray", linewidth=0.8, linestyle="--", alpha=0.6)
ax.legend(loc="upper right", fontsize=7, frameon=False)
ax.grid(True, alpha=0.25, linewidth=0.5)

out_base = REPO_ROOT / "figures" / "output" / "fig01_feasibility_scaling"
out_base.parent.mkdir(parents=True, exist_ok=True)

export_figure(fig, basename=str(out_base), formats=["pdf", "svg", "png"],
              size_inches=(3.5, 2.625), dpi=300, grayscale_preview=True)

print(f"Exported to {out_base}.[pdf|svg|png]")
