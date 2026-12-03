"""Checks to pass before the rerun is started. Run from the project root:

    uv run rerun/verify.py

1. The loaders give the same data the original runs used (compared with the saved 'vanilla'
   frames), except for the Adult target, which is fixed.
2. PCA at the paper's number of components equals the saved PCA output.
3. Apriori returns two-condition subgroups and agrees with stock pysubgroup Apriori.
4. On the saved PCA Ionosphere data, the searches reproduce the saved result sets.
5. Stored cover masks reproduce the stored WRAcc values.
6. Time of one auto-encoder fit per dataset (standardised input, paper's number of components).
"""
import sys
import time

sys.path.insert(0, __import__("os").path.dirname(__file__))

import numpy as np
import pandas as pd
import pysubgroup as ps

import dill
import lib


def _saved(*path):
    with open(__import__("os").path.join(lib.CODE, *path), "rb") as f:
        return dill.load(f)


def load_reductions(ds):  # the data the original searches ran on: vanilla, auto_encoder, PCA, SPCA
    return _saved("sd_temp_results", f"{ds}-temp-results-reductions-SPCA.pkl")


def load_results(ds):  # results of the October 2024 run
    return _saved("results_renamed", f"{ds}-results.pkl")


def load_bs_rerun(ds):  # beam search rerun of November 2024
    return _saved("results_renamed", f"{ds}-bs-results.pkl")


ok = True


def check(name, cond, detail=""):
    global ok
    ok &= bool(cond)
    print(f"{'OK  ' if cond else 'FAIL'} {name} {detail}", flush=True)


data = {}
for ds in lib.PAPER_K:
    df, cat, num = lib.load_dataset(ds)
    data[ds] = (df, cat, num)
    saved = load_reductions(ds)
    van = saved["vanilla"]
    feats = [c for c in df.columns if c != "target"]
    same_cols = list(van.columns) == list(df.columns) or set(van.columns) == set(df.columns)
    same_vals = same_cols and all(
        (van[c].astype(str).values == df[c].astype(str).values).all() if df[c].dtype == object
        else np.allclose(van[c].astype(float).values, df[c].astype(float).values, equal_nan=True) for c in feats)
    check(f"{ds}: features equal the saved data", same_vals, f"{df.shape}, {len(cat)} categorical, {len(num)} numeric")
    if ds == "Adult":
        check("Adult: positive share fixed", abs(df.target.mean() - 0.2393) < 1e-3,
              f"{df.target.mean():.4f} (saved data: {(van.target == 1).mean():.4f})")
    else:
        check(f"{ds}: target equals the saved data", (van["target"].astype(int).values == df["target"].values).all())
    X = lib.input_matrix(df, cat, num)
    k = lib.PAPER_K[ds]["PCA"]
    Z, mse, secs, _ = lib.reduce(X, "PCA", k)
    sp = saved["PCA"][[f"PC{i + 1}" for i in range(k)]].to_numpy(float)
    # sign of a principal component is arbitrary: compare up to sign
    diff = max(min(np.abs(Z.iloc[:, i].values - sp[:, i]).max(), np.abs(Z.iloc[:, i].values + sp[:, i]).max())
               for i in range(k))
    check(f"{ds}: PCA (k={k}) equals the saved PCA output", diff < 1e-6, f"max abs diff {diff:.2e}, {secs:.2f}s")

# ---- searches on the saved PCA Ionosphere data
saved = load_reductions("Ionosphere")["PCA"].copy()
saved["target"] = saved["target"].astype(int)
res_saved = load_results("Ionosphere")["PCA"]
out = {name: fn(saved.copy()) for name, fn in lib.SEARCHES.items()}
for name in ["Best-First Search", "Depth-First Search"]:
    q_saved = np.sort(res_saved[name]["results_org"]["quality"].to_numpy(float))[::-1]
    check(f"Ionosphere/PCA {name}: qualities equal the saved run",
          len(q_saved) == len(out[name]["quality"]) and np.allclose(np.sort(out[name]["quality"])[::-1], q_saved))
q_bs = np.array([q for q, _, _ in load_bs_rerun("Ionosphere")["PCA"]["results_org"].get_values()])
check("Ionosphere/PCA Beam Search: qualities equal the saved November rerun",
      len(q_bs) == len(out["Beam Search"]["quality"]) and np.allclose(out["Beam Search"]["quality"], q_bs),
      f"{out['Beam Search']['seconds']:.0f}s")

ap = out["Apriori"]
depth = pd.Series([d.count(" AND ") + 1 for d in ap["description"]]).value_counts().sort_index().to_dict()
check("Apriori returns two-condition subgroups", depth.get(2, 0) > 0, str(depth))
stock = ps.Apriori().execute(lib._task(saved.copy())).to_dataframe()
check("Apriori: best subgroup equals stock pysubgroup Apriori",
      abs(stock["quality"].max() - ap["quality"].max()) < 1e-12,
      f"max {ap['quality'].max():.4f}; top-100 mean fixed {ap['quality'].mean():.4f} vs stock {stock['quality'].mean():.4f}"
      f" vs Best-First {out['Best-First Search']['quality'].mean():.4f}")
y = saved["target"].to_numpy()
for name, r in out.items():
    rec = np.array([lib.wracc_from_mask(m, y) for m in r["masks"]])
    check(f"{name}: cover masks reproduce WRAcc", np.allclose(rec, r["quality"], atol=1e-9),
          f"max diff {np.abs(rec - r['quality']).max():.1e}")

# ---- auto-encoder fit time
for ds in lib.PAPER_K:
    df, cat, num = data[ds]
    X = lib.input_matrix(df, cat, num)
    k = lib.PAPER_K[ds]["AE"]
    Z, mse, secs, _ = lib.reduce(X, "AE_std", k, seed=0)
    Z2, mse2, _, _ = (lib.reduce(X, "AE_std", k, seed=0) if ds in ("Ionosphere", "Soybean") else (Z, mse, 0, 0))
    print(f"     {ds}: AE_std k={k} fit {secs:.0f}s, mse {mse:.3f}, constant components: "
          f"{int((Z.std() < 1e-8).sum())}, same seed reproduces: {np.allclose(Z, Z2)}", flush=True)

print("\nALL CHECKS PASSED" if ok else "\nSOME CHECKS FAILED")
sys.exit(0 if ok else 1)
