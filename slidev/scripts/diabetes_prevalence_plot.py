from pathlib import Path

import matplotlib.pyplot as plt


PERIODS = ["2001–04", "2005–08", "2009–12", "2013–16", "2017–20"]
TOTAL = [10.3, 10.6, 11.3, 12.0, 13.2]
DIAGNOSED = [7.1, 7.7, 8.1, 9.4, 10.0]
UNDIAGNOSED = [3.2, 2.9, 3.2, 2.6, 3.2]

OUTPUT = Path(__file__).resolve().parents[1] / "public" / "images" / "diabetes-prevalence.png"

fig, ax = plt.subplots(figsize=(10.2, 4.3), dpi=220)
fig.patch.set_facecolor("white")
ax.set_facecolor("white")

ax.plot(PERIODS, TOTAL, color="#929292", linewidth=3, marker="o", markersize=5, label="Total diabetes")
ax.plot(PERIODS, DIAGNOSED, color="#4f9bd6", linewidth=3, marker="o", markersize=5, label="Diagnosed diabetes")
ax.plot(PERIODS, UNDIAGNOSED, color="#ee8136", linewidth=3, marker="o", markersize=5, label="Undiagnosed diabetes")

ax.set_ylim(0, 16)
ax.set_yticks(range(0, 17, 2), [f"{v}%" for v in range(0, 17, 2)])
ax.set_ylabel("Age-adjusted percentage")
ax.set_xlabel("Time period", labelpad=12)
ax.grid(axis="y", color="#dedede", linewidth=0.8)
ax.set_axisbelow(True)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#c9c9c9")
ax.spines["bottom"].set_color("#c9c9c9")
ax.tick_params(axis="both", colors="#555555", length=0, pad=8, labelsize=10)
ax.legend(loc="upper left", frameon=False, ncol=3, fontsize=9, handlelength=2.2, columnspacing=1.5)

fig.tight_layout(pad=1.1)
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUTPUT, dpi=220, facecolor="white", bbox_inches="tight")
