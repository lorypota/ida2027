"""Runs the experiments. Resumable: a job whose result file exists is skipped.

    uv run rerun/runner.py                      # all jobs, one after the other
    uv run rerun/runner.py --shard 0/3          # worker 0 of 3: start 1/3 and 2/3 as well to run all jobs in parallel
    uv run rerun/runner.py --list               # print the job list and exit

One job = one dataset x reduction method x number of components x seed. It fits the reduction,
runs the four searches on the reduced data and writes rerun/results/<dataset>/<job>.npz with, per
search: runtime, WRAcc values, descriptions and the cover mask of every subgroup (bit-packed).
The reduced data itself is stored too, so every score can be recomputed later without refitting.

Jobs, on all 22 datasets unless stated:
  vanilla       no reduction. On the paper's six datasets all searches, with beam search only where
                it takes minutes (Ionosphere, Soybean, Mushroom, Adult). On the added datasets
                Best-First Search only.
  vanilla_beam  beam search without reduction on the added datasets except the two widest
                (gina_agnostic, Bioresponse), and on Arrhythmia and Indoor
  PCA, SPCA     at every k in lib.K_GRID
  AE_std, AE_shallow, UMAP   every k in lib.K_GRID, every seed in lib.SEEDS
  AE_raw        auto-encoder on raw input as in the paper: its six datasets, its k, every seed
  SPCA_c10, SPCA_c5   SparsePCA with at most 10 or 5 input columns per component on average,
                every k in lib.K_GRID; the loadings are stored
  AE_2022       reproduction of Van der Haar et al. (IDA 2022): their six datasets, their k and
                their scaling (lib.HAAR_2022), every seed; PCA at the same k
"""
import argparse
import os
import signal
import sys
import time
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.preprocessing import StandardScaler  # noqa: E402

RESULTS = os.path.join(lib.ROOT, "rerun", "results")
# more than 100 attributes: beam search without reduction takes hours to days
SLOW_VANILLA_BEAM = ["Arrhythmia", "Indoor", "madelon", "musk", "gina_agnostic", "Bioresponse", "clean1"]
TIME_LIMIT = 72 * 3600  # seconds per job; a job over it is marked and skipped


def jobs():
    out = [(ds, "vanilla", 0, 0) for ds in lib.DATASETS]
    for ds in lib.DATASETS:
        for k in lib.K_GRID:
            out += [(ds, "PCA", k, 0), (ds, "SPCA", k, 0)]
    for ds in lib.PAPER_K:
        for seed in lib.SEEDS:
            out.append((ds, "AE_raw", lib.PAPER_K[ds]["AE"], seed))
    for seed in lib.SEEDS:  # one full pass over everything per seed
        for ds in lib.DATASETS:
            for method in ["AE_std", "AE_shallow", "UMAP"]:
                for k in lib.K_GRID:
                    out.append((ds, method, k, seed))
    for ds, (k, _, _) in lib.HAAR_2022.items():
        out += [(ds, "AE_2022", k, seed) for seed in lib.SEEDS]
        if k not in lib.K_GRID:
            out.append((ds, "PCA", k, 0))
    # beam search without reduction on the added datasets: a job of its own, last
    out += [(ds, "vanilla_beam", 0, 0) for ds in lib.NEW_DATASETS if ds not in SLOW_VANILLA_BEAM]
    for c in lib.SPARSE_COLUMNS:
        out += [(ds, f"SPCA_c{c}", k, 0) for ds in lib.DATASETS for k in lib.K_GRID]
    # not on gina_agnostic and Bioresponse (970 and 1,776 columns): an estimated five days and more
    out += [(ds, "vanilla_beam", 0, 0) for ds in ["clean1", "musk", "Arrhythmia", "madelon", "Indoor"]]
    return out


def job_name(job):
    ds, method, k, seed = job
    return f"{method}" if method.startswith("vanilla") else f"{method}_k{k}_s{seed}"


def job_path(job):
    return os.path.join(RESULTS, job[0], job_name(job) + ".npz")


_cache = {}


def dataset(ds):
    if ds not in _cache:
        _cache.clear()  # keep one dataset in memory
        df, cat, num = lib.load_dataset(ds)
        _cache[ds] = (df, cat, num, lib.input_matrix(df, cat, num))
    return _cache[ds]


def run(job):
    ds, method, k, seed = job
    df, cat, num, X = dataset(ds)
    save = dict(dataset=ds, method=method, k=k, seed=seed, n_rows=len(df), n_input_columns=X.shape[1],
                target=df["target"].to_numpy(np.int8))
    if method.startswith("vanilla"):
        data = df
        if method == "vanilla_beam":
            searches = ["Beam Search"]
        elif ds in lib.NEW_DATASETS:
            searches = ["Best-First Search"]
        else:
            searches = [s for s in lib.SEARCHES if not (s == "Beam Search" and ds in SLOW_VANILLA_BEAM)]
    else:
        if method == "AE_2022":
            X = X.copy()
            if lib.HAAR_2022[ds][1]:  # numeric columns come last in X
                X[:, -len(num):] = StandardScaler().fit_transform(X[:, -len(num):])
            method = "AE_raw"
        Z, mse, secs, _ = lib.reduce(X, method, k, seed)
        save.update(reduced=Z.to_numpy(np.float64), reduction_seconds=secs, reduction_mse=mse, **Z.attrs)
        data = pd.concat([df[["target"]].reset_index(drop=True), Z], axis=1)
        # the three exhaustive searches give identical results on the paper's six datasets: one is enough
        searches = list(lib.SEARCHES) if method in ("PCA", "SPCA", "AE_std", "AE_raw") and ds in lib.PAPER_K \
            else lib.SEARCH2
    for s in searches:
        r = lib.SEARCHES[s](data.copy())
        key = s.replace(" ", "_").replace("-", "_")
        save[f"{key}__seconds"] = r["seconds"]
        save[f"{key}__quality"] = r["quality"]
        save[f"{key}__description"] = np.array(r["description"], dtype=object)
        save[f"{key}__masks"] = np.packbits(r["masks"], axis=1)
    save["searches"] = np.array(searches, dtype=object)
    path = job_path(job)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp.npz"
    np.savez_compressed(tmp, **save)
    os.replace(tmp, path)


def _alarm(signum, frame):
    raise TimeoutError


signal.signal(signal.SIGALRM, _alarm)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--method", default="", help="only jobs whose method starts with this")
    args = ap.parse_args()
    all_jobs = [j for j in jobs() if j[1].startswith(args.method)]
    if args.list:
        for j in all_jobs:
            print(job_name(j), j[0], "done" if os.path.exists(job_path(j)) else "")
        print(len(all_jobs), "jobs,", sum(os.path.exists(job_path(j)) for j in all_jobs), "done")
        return
    i, n = map(int, args.shard.split("/"))
    mine = all_jobs[i::n]
    print(f"shard {i}/{n}: {len(mine)} jobs", flush=True)
    failed = 0
    for job in mine:
        if os.path.exists(job_path(job)) or os.path.exists(job_path(job) + ".timeout"):
            continue
        t0 = time.time()
        try:
            signal.alarm(TIME_LIMIT)
            run(job)
            signal.alarm(0)
            print(f"{time.strftime('%H:%M:%S')} done {job[0]}/{job_name(job)} in {time.time() - t0:.0f}s", flush=True)
        except TimeoutError:
            os.makedirs(os.path.dirname(job_path(job)), exist_ok=True)
            open(job_path(job) + ".timeout", "w").write(f"over {TIME_LIMIT}s\n")
            print(f"{time.strftime('%H:%M:%S')} TIMEOUT {job[0]}/{job_name(job)}", flush=True)
        except Exception:
            signal.alarm(0)
            failed += 1
            print(f"{time.strftime('%H:%M:%S')} FAILED {job[0]}/{job_name(job)}", flush=True)
            traceback.print_exc()
            sys.stderr.flush()
    print(f"shard {i}/{n} finished, {failed} failed", flush=True)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
