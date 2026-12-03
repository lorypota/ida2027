"""Prints the two tables of the paper and the statistical comparison, from rerun/out/.

    uv run rerun/tables.py
"""
import itertools
import os

import pandas as pd
from scipy import stats

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
M = ["PCA", "SPCA", "AE_shallow", "AE_std", "UMAP"]
BFS, BEAM = "Best-First Search", "Beam Search"

t = pd.read_csv(os.path.join(OUT, "tidy.csv"))
s = pd.read_csv(os.path.join(OUT, "scores.csv"))
g = t[t.method.isin(M) & t.k.between(3, 7) & t.search.isin([BFS, BEAM])]
s = s[s.method.isin(M) & s.k.between(3, 7)]


def quality(search):  # per dataset and method: best WRAcc, mean over k and seeds
    return g[g.search == search].groupby(["dataset", "method"]).max_wracc.mean().unstack()[M]


def unreduced(search):
    return t[(t.method == "vanilla") & (t.search == search)].set_index("dataset").max_wracc


both = (quality(BFS) + quality(BEAM)) / 2
print("Friedman p = %.3f" % stats.friedmanchisquare(*[both[m] for m in M]).pvalue)
pairs = {(a, b): stats.wilcoxon(both[a], both[b]).pvalue for a, b in itertools.combinations(M, 2)}
adjusted = 0
for i, (pair, p) in enumerate(sorted(pairs.items(), key=lambda x: x[1])):  # Holm's procedure
    adjusted = max(adjusted, min(1, p * (len(pairs) - i)))
    print("  %-10s vs %-10s p = %.3f" % (*pair, adjusted))

table1 = pd.DataFrame({"Rank": both.rank(axis=1, ascending=False).mean().round(2)})
table1["W/L"] = [("%d/%d" % ((both[m] > both.AE_std).sum(), (both[m] < both.AE_std).sum())) for m in M]
for name, search in [("BFS", BFS), ("Beam", BEAM)]:
    kept = quality(search).div(unreduced(search), axis=0).dropna()
    table1[name] = (100 * kept.median()).round(0).astype(int).astype(str) + "%"
table1["Fit (s)"] = s.groupby(["dataset", "method"]).fit_seconds.mean().unstack()[M].median().round(2)
table1["FCS"] = s.groupby(["dataset", "method"]).fcs_abs.mean().unstack()[M].median().round(2)
table1["FCSS"] = s.groupby(["dataset", "method"]).fcss.mean().unstack()[M].median().round(2)
print("\nTable 1\n" + table1.to_string())

table2 = quality(BFS).round(3)
table2["None"] = unreduced(BFS).round(3)
print("\nTable 2\n" + table2.to_string())
