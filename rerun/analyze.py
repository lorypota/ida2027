"""Tables from the rerun. Works on whatever jobs have finished; rerun it when more are done.

    uv run rerun/analyze.py

Outputs in rerun/out/:
  tidy.csv            one row per job x search: runtime, max / mean WRAcc, coverage, ...
  scores.csv          one row per reduction job: FCS (absolute value), FCS as coded, FCSS,
                      redundancy of components, fit time, reconstruction error
  summary.md          the comparisons, with counts of finished jobs

Definitions used here (the corrected ones):
  WRAcc       recomputed from each subgroup's cover on the fixed target
  mean WRAcc  over the subgroups with WRAcc > 0 only (a top-100 list on a small search space
              otherwise fills up with negative subgroups), and the count of those is reported
  coverage    share of rows in at least one subgroup with WRAcc > 0
  FCS         mean over components of max |Spearman| with an input column
  FCSS        share of |Spearman| values below 0.05, input columns = one-hot categorical + numeric
  DBI         Davies-Bouldin index of the subgroups in the standardised component space, as in
              code/methods/interpretabilityMeasures.py (lower is better), over distinct non-empty
              covers: two subgroups with the same cover have distance 0 and would dominate it
"""
import glob
import os
import sys
from math import comb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy.stats import rankdata  # noqa: E402

OUT = os.path.join(lib.ROOT, "rerun", "out")
os.makedirs(OUT, exist_ok=True)
RES = os.path.join(lib.ROOT, "rerun", "results")
TOL = 1e-9


def spearman_matrix(Z, X):
    R = np.apply_along_axis(rankdata, 0, Z)
    R = (R - R.mean(0)) / R.std(0)
    Xr = np.apply_along_axis(rankdata, 0, X)
    sd = Xr.std(0)
    with np.errstate(divide="ignore", invalid="ignore"):
        C = (R.T @ (Xr - Xr.mean(0))) / len(Z) / sd
    return np.where(sd > 0, C, 0.0)


def dbi(masks, Z):
    masks = np.unique(masks[masks.any(1)], axis=0)
    if len(masks) < 2:
        return np.nan
    sd = Z.std(0)
    F = (Z - Z.mean(0)) / np.where(sd > 0, sd, 1)
    cent = np.array([F[m].mean(0) for m in masks])
    coh = np.array([np.linalg.norm(F[m] - c, axis=1).mean() for m, c in zip(masks, cent)])
    dist = np.linalg.norm(cent[:, None] - cent[None], axis=2)
    np.fill_diagonal(dist, np.inf)
    return float(((coh[:, None] + coh[None]) / np.maximum(dist, np.finfo(float).eps)).max(1).mean())


rows, scores = [], []
inputs = {}
for path in sorted(glob.glob(os.path.join(RES, "*", "*.npz"))):
    if path.endswith(".tmp.npz"):
        continue
    d = np.load(path, allow_pickle=True)
    ds, method, k, seed = str(d["dataset"]), str(d["method"]), int(d["k"]), int(d["seed"])
    n, y = int(d["n_rows"]), d["target"].astype(float)
    base = dict(dataset=ds, method=method.replace("vanilla_beam", "vanilla"), k=k, seed=seed)
    for s in d["searches"]:
        key = s.replace(" ", "_").replace("-", "_")
        q = d[key + "__quality"]
        m = np.unpackbits(d[key + "__masks"], axis=1)[:, :n].astype(bool)
        pos = q > TOL
        rows.append(dict(base, search=s, runtime_s=float(d[key + "__seconds"]), n_subgroups=len(q),
                         n_positive=int(pos.sum()), max_wracc=float(q.max()) if len(q) else np.nan,
                         mean_wracc_all=float(q.mean()) if len(q) else np.nan,
                         mean_wracc_positive=float(q[pos].mean()) if pos.any() else 0.0,
                         coverage=float(m[pos].any(0).mean()) if pos.any() else 0.0,
                         coverage_all=float(m.any(0).mean()) if len(q) else 0.0,
                         n_distinct_covers=len({r.tobytes() for r in np.packbits(m, axis=1)}),
                         dbi=dbi(m, d["reduced"]) if "reduced" in d.files else np.nan))
    if "reduced" in d.files:
        if ds not in inputs:
            df, cat, num = lib.load_dataset(ds)
            inputs = {ds: lib.input_matrix(df, cat, num)}
        Z = d["reduced"]
        live = Z.std(0) > 1e-12
        C = spearman_matrix(Z[:, live], inputs[ds]) if live.any() else np.zeros((0, inputs[ds].shape[1]))
        cc = np.abs(np.corrcoef(np.apply_along_axis(rankdata, 0, Z[:, live]).T)) if live.sum() > 1 else np.zeros((1, 1))
        np.fill_diagonal(cc, 0)
        scores.append(dict(base, n_inputs=inputs[ds].shape[1], fit_seconds=float(d["reduction_seconds"]), mse=float(d["reduction_mse"]),
                           constant_components=int((~live).sum()),
                           columns_per_component=float((d["loadings"] != 0).sum(1).mean()) if "loadings" in d.files else np.nan,
                           fcs_abs=float(np.abs(C).max(1).sum() / k), fcs_as_coded=float(C.max(1).sum() / k),
                           fcss=float(1 - (np.abs(C) >= 0.05).sum() / (k * C.shape[1])),
                           max_corr_between_components=float(cc.max())))

tidy = pd.DataFrame(rows)
tidy.to_csv(os.path.join(OUT, "tidy.csv"), index=False)
sc = pd.DataFrame(scores)
sc.to_csv(os.path.join(OUT, "scores.csv"), index=False)
everything, all_scores = tidy, sc
# the reproduction of the 2022 paper (section 9) and the sparser SparsePCA (section 10) are kept
# out of the other sections
extra = lambda t: (t.method == "AE_2022") | t.method.str.startswith("SPCA_c")  # noqa: E731
tidy = tidy[(tidy.method == "vanilla") | (tidy.k.isin(lib.K_GRID) & ~extra(tidy))]
sc = sc[sc.k.isin(lib.K_GRID) & ~extra(sc)]


# ------------------------------------------------------------------ statistics
def signed_rank_p(d):
    d = np.asarray(d, float)
    d = d[np.abs(d) > TOL]
    if len(d) == 0:
        return np.nan
    r2 = np.rint(2 * rankdata(np.abs(d))).astype(int)
    dist = np.zeros(r2.sum() + 1)
    dist[0] = 1
    for r in r2:
        new = dist.copy()
        new[r:] += dist[:-r]
        dist = new
    dist /= 2.0 ** len(d)
    w = int(r2[d > 0].sum())
    return min(1.0, 2 * dist[: min(w, r2.sum() - w) + 1].sum())


def wtl(d):
    d = np.asarray(d, float)
    return f"{int((d > TOL).sum())}/{int((np.abs(d) <= TOL).sum())}/{int((d < -TOL).sum())}"


def fmt_p(p):
    return "n/a" if np.isnan(p) else f"{p:.3f}"


md = ["# Rerun: results so far", ""]
done = tidy.drop_duplicates(["dataset", "method", "k", "seed"]).groupby(["dataset", "method"]).size().unstack(fill_value=0)
md += ["Finished jobs (of: vanilla 1 or 2, PCA 5, SPCA 5, AE_std 25, AE_shallow 25, UMAP 25 per dataset; "
       "AE_raw 5 on the paper's six):", "", done.reindex(lib.DATASETS).to_markdown(), ""]
timeouts = sorted(os.path.relpath(f, RES) for f in glob.glob(os.path.join(RES, "*", "*.timeout")))
if timeouts:
    md += ["Jobs stopped at the time limit: " + ", ".join(timeouts), ""]
SEARCH2 = lib.SEARCH2
NONLINEAR = ["AE_std", "AE_shallow", "UMAP"]
red = tidy[tidy.method != "vanilla"]
# mean over seeds: one value per dataset x method x k x search
agg = red.groupby(["dataset", "method", "k", "search"], as_index=False)[
    ["max_wracc", "mean_wracc_positive", "coverage", "runtime_s", "dbi"]].mean()


def at(method, metric):
    return agg[agg.method == method].set_index(["dataset", "k", "search"])[metric]


md += ["## 1. Are the three exhaustive searches the same?", ""]
p = tidy.pivot_table(index=["dataset", "method", "k", "seed"], columns="search", values="max_wracc")
if {"Apriori", "Best-First Search", "Depth-First Search"} <= set(p.columns):
    pp = p.dropna(subset=["Apriori", "Best-First Search", "Depth-First Search"])
    md += [f"Max WRAcc identical for Apriori, Best-First and Depth-First Search in "
           f"{int(((pp['Apriori'] - pp['Best-First Search']).abs() < TOL).sum())} of {len(pp)} jobs (Apriori vs Best-First) and "
           f"{int(((pp['Depth-First Search'] - pp['Best-First Search']).abs() < TOL).sum())} of {len(pp)} (Depth-First vs Best-First).", ""]

md += ["## 2. Linear against non-linear methods, equal number of components", "",
       "Unit: dataset x k x search (Best-First, Beam). Seeded methods = mean over seeds. "
       "W/T/L of the first method. Wilcoxon: exact two-sided signed-rank. Only complete datasets count: "
       "all five k and, for seeded methods, all five seeds. DBI: lower is better, so the difference is "
       "second minus first and W still means the first method is better.", ""]
full = red.groupby(["dataset", "method"]).apply(lambda g: g[["k", "seed"]].drop_duplicates().shape[0])
complete = {(ds, m) for (ds, m), c in full.items() if c >= (5 if m in ("PCA", "SPCA") else 25)}
agg = agg[[(ds, m) in complete for ds, m in zip(agg.dataset, agg.method)]]
for a, b in [(x, y) for x in ("PCA", "SPCA") for y in NONLINEAR] + [("PCA", "SPCA")]:
    md += [f"### {a} vs {b}", "", "| metric | units | W/T/L | median diff | Wilcoxon p | per dataset (mean over k and search) W/T/L | p |",
           "|---|---|---|---|---|---|---|"]
    for metric in ["max_wracc", "mean_wracc_positive", "coverage", "dbi"]:
        A, B = at(a, metric), at(b, metric)
        idx = A.index.intersection(B.index)
        idx = [i for i in idx if i[2] in SEARCH2]
        if not idx:
            continue
        dd = (A.loc[idx] - B.loc[idx]) * (-1 if metric == "dbi" else 1)
        per_ds = dd.groupby(level="dataset").mean()
        md.append(f"| {metric} | {len(dd)} | {wtl(dd)} | {np.median(dd):+.4f} | {fmt_p(signed_rank_p(dd))} | "
                  f"{wtl(per_ds)} ({len(per_ds)} datasets) | {fmt_p(signed_rank_p(per_ds))} |")
    md.append("")

md += ["## 3. Does standardising the auto-encoder's input matter? (paper's number of components)", "",
       "Max WRAcc, mean and range over 5 seeds. AE_raw = the paper's setup, AE_std = standardised input. "
       "PCA and SPCA at the same k for reference.", "",
       "| dataset | k | search | AE_raw | AE_std | PCA | SPCA |", "|---|---|---|---|---|---|---|"]
for ds in lib.PAPER_K:
    k = lib.PAPER_K[ds]["AE"]
    for s in SEARCH2:
        cells = []
        for mth in ["AE_raw", "AE_std", "PCA", "SPCA"]:
            v = red[(red.dataset == ds) & (red.method == mth) & (red.k == k) & (red.search == s)]["max_wracc"]
            cells.append("-" if v.empty else (f"{v.mean():.3f} ({v.min():.3f}-{v.max():.3f}, n={len(v)})" if len(v) > 1 else f"{v.iloc[0]:.3f}"))
        md.append(f"| {ds} | {k} | {s} | " + " | ".join(cells) + " |")
md.append("")

md += ["## 4. Number of components: max WRAcc by k", ""]
for s in SEARCH2:
    t = agg[agg.search == s].pivot_table(index=["dataset", "method"], columns="k", values="max_wracc")
    md += [f"### {s}", "", t.reindex(lib.DATASETS, level=0).round(3).to_markdown(), ""]

md += ["## 5. Against no reduction", ""]
van = tidy[tidy.method == "vanilla"].set_index(["dataset", "search"])
lines = ["| dataset | search | no reduction: max WRAcc | runtime | best reduced (method, k): max WRAcc | PCA at paper k (k=5 on the added datasets) | speed-up PCA |", "|---|---|---|---|---|---|---|"]
for ds in lib.DATASETS:
    for s in SEARCH2:
        if (ds, s) not in van.index:
            continue
        v = van.loc[(ds, s)]
        sub = agg[(agg.dataset == ds) & (agg.search == s)]
        if sub.empty:
            continue
        b = sub.loc[sub.max_wracc.idxmax()]
        pk = sub[(sub.method == "PCA") & (sub.k == lib.PAPER_K.get(ds, {"PCA": 5})["PCA"])]
        pcell = "-" if pk.empty else f"{pk.max_wracc.iloc[0]:.3f}"
        sp = "-" if pk.empty else f"{v.runtime_s / pk.runtime_s.iloc[0]:.0f}x"
        lines.append(f"| {ds} | {s} | {v.max_wracc:.3f} | {v.runtime_s:.1f}s | {b.max_wracc:.3f} ({b.method}, k={b.k}) | {pcell} | {sp} |")
md += lines + [""]

if len(sc):
    md += ["## 6. Component scores (FCS with absolute value, FCSS), mean over k and seeds", ""]
    t = sc.groupby(["dataset", "method"])[["fcs_abs", "fcs_as_coded", "fcss", "max_corr_between_components", "fit_seconds", "constant_components"]].mean()
    md += [t.reindex(lib.DATASETS, level=0).round(3).to_markdown(), ""]

md += ["## 7. Per dataset: max WRAcc, mean over k and seeds", ""]
for s in SEARCH2:
    t = agg[agg.search == s].pivot_table(index="dataset", columns="method", values="max_wracc")
    t["no reduction"] = van.xs(s, level="search")["max_wracc"] if s in van.index.get_level_values("search") else np.nan
    t.insert(0, "inputs", sc.groupby("dataset").n_inputs.first())
    t["best"] = t[[c for c in ["PCA", "SPCA"] + NONLINEAR if c in t]].dropna(how="all").idxmax(axis=1)
    md += [f"### {s}", "", t.reindex(lib.DATASETS).round(3).to_markdown(), ""]

md += ["## 8. Per dataset: DBI of the subgroups, mean over k and seeds (lower is better)", ""]
for s in SEARCH2:
    t = agg[agg.search == s].pivot_table(index="dataset", columns="method", values="dbi")
    t["best"] = t.idxmin(axis=1)
    md += [f"### {s}", "", t.reindex(lib.DATASETS).round(2).to_markdown(), ""]

md += ["## 9. Reproduction of Van der Haar et al. (IDA 2022), Best-First Search", "",
       "Their number of components and scaling. Max WRAcc: as reported, in our runs (5 seeds), with PCA at the same k.", "",
       "| dataset | k | reported | our runs: min - max | PCA | no reduction |", "|---|---|---|---|---|---|"]
bfs = everything[everything.search == "Best-First Search"]
for ds, (k, _, reported) in lib.HAAR_2022.items():
    b = bfs[bfs.dataset == ds]
    v = b[b.method == "AE_2022"].max_wracc
    cells = ["-" if v.empty else f"{v.min():.3f} - {v.max():.3f} (n={len(v)})"]
    cells += ["-" if x.empty else f"{x.iloc[0]:.3f}" for x in (b[(b.method == "PCA") & (b.k == k)].max_wracc, b[b.method == "vanilla"].max_wracc)]
    md.append(f"| {ds} | {k} | {reported:.3f} | " + " | ".join(cells) + " |")
md.append("")

md += ["## 10. SparsePCA with fewer input columns per component", "",
       "SPCA_c10 and SPCA_c5: the penalty is raised per dataset until a component uses at most 10 or 5 input columns "
       "on average. Max WRAcc is the mean over k and both searches; W/T/L counts datasets where the method in the row is better.", "",
       "| method | datasets | columns per component, median (min - max) | max WRAcc relative to SPCA, median | W/T/L vs SPCA | W/T/L vs PCA (p) | W/T/L vs AE_std (p) |",
       "|---|---|---|---|---|---|---|"]
grid = everything[everything.k.isin(lib.K_GRID) & everything.search.isin(lib.SEARCH2)]
q = grid.groupby(["dataset", "method", "k", "search"]).max_wracc.mean().groupby(["dataset", "method"]).mean().unstack()
for m in ["SPCA"] + [f"SPCA_c{c}" for c in lib.SPARSE_COLUMNS]:
    if m not in q:
        continue
    b = q.dropna(subset=[m, "SPCA", "PCA", "AE_std"])
    c = all_scores[all_scores.method == m].groupby("dataset").columns_per_component.mean().dropna()
    cols = "not stored" if c.empty else f"{c.median():.1f} ({c.min():.1f} - {c.max():.1f})"
    vs = " | ".join(f"{wtl(b[m] - b[o])} ({fmt_p(signed_rank_p(b[m] - b[o]))})" for o in ["PCA", "AE_std"])
    md.append(f"| {m} | {len(b)} | {cols} | {(b[m] / b.SPCA).median() * 100:.0f}% | {wtl(b[m] - b.SPCA)} | {vs} |")
md.append("")

open(os.path.join(OUT, "summary.md"), "w").write("\n".join(md) + "\n")
print("\n".join(md))
