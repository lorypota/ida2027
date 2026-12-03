"""Figures from the tables written by analyze.py.

    uv run rerun/figures.py

Writes to rerun/out/, as PDF at the LNCS text width:
  fig_reproduction.pdf   reported values of Van der Haar et al. (IDA 2022) against repeated runs
  fig_seeds.pdf          every auto-encoder run against PCA with the same number of components
  fig_break_even.pdf     number of searches after which fitting the reduction has paid off
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

OUT = os.path.join(lib.ROOT, "rerun", "out")
W = 4.8  # LNCS text width in inches
plt.rcParams.update({"font.size": 8, "axes.labelsize": 8, "legend.fontsize": 7, "xtick.labelsize": 7,
                     "ytick.labelsize": 7, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.linewidth": 0.6, "pdf.fonttype": 42, "legend.frameon": False,
                     "savefig.bbox": "tight", "savefig.pad_inches": 0.03})
PCA, AE, SHALLOW, REPORTED = "#0072B2", "#D55E00", "#E69F00", "#8B2E00"  # Okabe-Ito
BFS = "Best-First Search"

tidy = pd.read_csv(os.path.join(OUT, "tidy.csv"))
scores = pd.read_csv(os.path.join(OUT, "scores.csv"))
bfs = tidy[tidy.search == BFS]
grid = bfs[bfs.k.isin(lib.K_GRID)]
vanilla = bfs[bfs.method == "vanilla"].set_index("dataset")


def finish(ax, fig, name, **legend):
    ax.grid(axis="x", lw=0.3, color="0.88")
    ax.set_axisbelow(True)
    ax.legend(loc="lower center", **legend)
    fig.savefig(os.path.join(OUT, name + ".pdf"))
    plt.close(fig)


# ---- reproduction of the 2022 results, their six datasets
six = ["Ionosphere", "Soybean", "Mushroom", "Adult", "Arrhythmia", "Indoor"]
fig, ax = plt.subplots(figsize=(W, 3.1))
for i, ds in enumerate(six):
    y = len(six) - 1 - i
    k, _, reported = lib.HAAR_2022[ds]
    rows = [(grid[(grid.dataset == ds) & (grid.method == "PCA")], 0.26, PCA, "o", "PCA, 5 sizes"),
            (grid[(grid.dataset == ds) & (grid.method == "AE_std")], 0.0, AE, "D", "Auto-encoder, our setup: 5 sizes x 5 seeds"),
            (bfs[(bfs.dataset == ds) & (bfs.method == "AE_2022")], -0.26, REPORTED, "s", "Auto-encoder, 2022 setup: 1 size x 5 seeds")]
    for runs, dy, colour, marker, label in rows:
        v = runs.max_wracc.to_numpy()
        ax.plot([v.min(), v.max()], [y + dy] * 2, color=colour, lw=0.7, alpha=0.5)
        ax.scatter(v, np.full(len(v), y + dy), s=11, marker=marker, color=colour, alpha=0.7, lw=0, label=label if i == 0 else None)
    ax.plot([reported] * 2, [y - 0.4, y - 0.12], color=REPORTED, lw=1.8, label="Value reported in 2022, one run" if i == 0 else None)
    ax.plot([vanilla.max_wracc[ds]] * 2, [y - 0.4, y + 0.4], color="black", lw=1.2, ls=(0, (2, 1)), label="No reduction" if i == 0 else None)
ax.set_yticks(range(len(six)))
ax.set_yticklabels(six[::-1])
ax.set_xlim(0, 0.26)
ax.set_xlabel("WRAcc of the best subgroup (higher is better)")
finish(ax, fig, "fig_reproduction", bbox_to_anchor=(0.42, 1.0), ncol=2, handletextpad=0.3, columnspacing=1.2)

# ---- every auto-encoder run against PCA with the same number of components
ae = grid[grid.method == "AE_std"].copy()
pca = grid[grid.method == "PCA"].set_index(["dataset", "k"]).max_wracc
ae["rel"] = ae.max_wracc / pca.reindex(list(zip(ae.dataset, ae.k))).to_numpy()
wins = (ae.rel > 1).groupby(ae.dataset).sum()
order = wins.sort_values(kind="stable").index
fig, ax = plt.subplots(figsize=(W, 3.4))
ax.axvspan(1, 4, color=AE, alpha=0.06, lw=0)
for i, ds in enumerate(order):
    v = np.clip(ae[ae.dataset == ds].rel.to_numpy(), 0.26, 2.9)  # runs beyond the axis are drawn at its limit
    ax.plot([v.min(), v.max()], [i, i], color=AE, lw=0.6, alpha=0.4)
    ax.scatter(v, np.full(len(v), i), s=7, color=AE, alpha=0.65, lw=0,
               label="one auto-encoder run (5 seeds x 5 sizes per dataset)" if i == 0 else None)
    ax.text(3.35, i, f"{wins[ds]} of 25", fontsize=6, va="center")
ax.axvline(1, color=PCA, lw=1.3, label="PCA with the same number of components")
ax.text(3.35, len(order) + 0.1, "runs that\nbeat PCA", fontsize=6, va="bottom", color="0.3")
ax.set_xscale("log")
ax.set_xlim(0.25, 3.1)
ax.set_xticks([1 / 3, 0.5, 1, 2])
ax.set_xticklabels(["a third", "half", "equal", "double"])
ax.minorticks_off()
ax.set_yticks(range(len(order)))
ax.set_yticklabels(order, fontsize=6)
ax.set_ylim(-0.7, len(order) + 0.6)
ax.set_xlabel("quality of the best subgroup, relative to PCA")
finish(ax, fig, "fig_seeds", bbox_to_anchor=(0.5, 1.02), ncol=1, handletextpad=0.4)
cell = ae.groupby(["dataset", "k"]).rel.agg(["max", "median", "min"])
print(f"auto-encoder runs that beat PCA: {int(wins.sum())} of {len(ae)}; datasets with at least one: {int((wins > 0).sum())}")
print("settings where the auto-encoder beats PCA with its best / median / worst seed (%):",
      [round((cell[c] > 1).mean() * 100) for c in cell])

# ---- after how many searches has fitting the reduction paid off?
methods = {"PCA": ("PCA", PCA), "AE_shallow": ("Shallow auto-encoder", SHALLOW), "AE_std": ("Auto-encoder", AE)}
fit = scores[scores.k.isin(lib.K_GRID)].groupby(["dataset", "method"]).fit_seconds.mean().unstack()
search = grid.groupby(["dataset", "method"]).runtime_s.mean().unstack()
base = vanilla.runtime_s
n = np.logspace(0, 3, 400)
fig, ax = plt.subplots(figsize=(W * 0.8, 2.2))
for m, (label, colour) in methods.items():
    even = fit[m][base.index] / (base - search[m][base.index])  # searches needed; negative if the search is not faster
    ax.step(n, [((even > 0) & (even < x)).sum() for x in n], where="post", color=colour, lw=1.5, label=label)
    print(f"{label}: searches to recover the fit, median {even[even > 0].median():.1f}")
ax.set_xscale("log")
ax.set_xticks([1, 10, 100, 1000])
ax.set_xticklabels(["1", "10", "100", "1,000"])
ax.minorticks_off()
ax.set_ylim(0, len(base) + 1)
ax.set_yticks([0, 5, 10, 15, 20, len(base)])
ax.set_xlabel("searches on the same reduced data (log scale)")
ax.set_ylabel("number of datasets where\nreducing saves time")
ax.grid(axis="y", lw=0.3, color="0.88")
finish(ax, fig, "fig_break_even", bbox_to_anchor=(0.5, 1.0), ncol=3, columnspacing=1.5)
