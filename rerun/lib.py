"""Shared code for the experiments: data, reduction, searches.

The methods themselves are in code/methods. Compared with the runs behind the first version of
the paper: every method is run on the same grid of components (K_GRID), the auto-encoder gets
standardised input and is run with several seeds (SEEDS), and each subgroup's cover is stored so
that every score can be recomputed afterwards.

Widened run (30 November): sixteen more public datasets from OpenML (NEW_DATASETS), and two more
non-linear methods on standardised input: 'AE_shallow' (a second, small auto-encoder) and 'UMAP'.

Unchanged on purpose: the network architecture and training settings, the PCA and SPCA calls,
Best-First and Depth-First Search, and beam search (width 100, depth 3, 100 results).
"""
import os
import sys
import time

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "TF_NUM_INTRAOP_THREADS", "TF_NUM_INTEROP_THREADS"):
    os.environ.setdefault(_v, "1")  # one core per worker process
sys.dont_write_bytecode = True

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = os.path.join(ROOT, "code")
sys.path.insert(1, os.path.join(CODE, "methods"))

import warnings  # noqa: E402

warnings.filterwarnings("ignore")

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import pysubgroup as ps  # noqa: E402
from sklearn.preprocessing import OneHotEncoder, StandardScaler  # noqa: E402

from adjPysubgroup import adjusted_Apriori, adjusted_BestFirstSearch, adjusted_DFS  # noqa: E402
from beamSearch import EMM, as_string  # noqa: E402
from data_methods import getData  # noqa: E402

DATASETS = ["Ionosphere", "Soybean", "Arrhythmia", "Mushroom", "Adult", "Indoor"]
K_GRID = [3, 4, 5, 6, 7]
SEEDS = [0, 1, 2, 3, 4]
# components used in the paper (Table 1); its keys are the paper's six datasets
PAPER_K = {
    "Ionosphere": {"AE": 5, "PCA": 5, "SPCA": 5},
    "Mushroom": {"AE": 5, "PCA": 7, "SPCA": 7},
    "Adult": {"AE": 3, "PCA": 5, "SPCA": 5},
    "Soybean": {"AE": 6, "PCA": 4, "SPCA": 4},
    "Arrhythmia": {"AE": 5, "PCA": 4, "SPCA": 4},
    "Indoor": {"AE": 4, "PCA": 4, "SPCA": 4},
}

# Setup and reported result of Van der Haar et al. (IDA 2022), Tables 1 and 2b:
# dataset -> (number of components, numeric columns standardised, max WRAcc with Best-First Search)
HAAR_2022 = {
    "Ionosphere": (5, False, 0.089),
    "Soybean": (9, False, 0.115),
    "Adult": (7, True, 0.053),
    "Mushroom": (5, False, 0.113),
    "Arrhythmia": (8, True, 0.058),
    "Indoor": (9, False, 0.109),
}

# Added datasets: name -> OpenML data id. All binary classification, no missing values.
# Rules applied to every one of them, in load_openml(): positive class = the minority class (the
# last label in sorted order when the classes are equal in size); categorical columns with more
# than 50 distinct values are dropped (identifiers); columns are renamed a0, a1, ...
NEW_DATASETS = {
    "credit-g": 31, "wdbc": 1510, "sonar": 40, "spambase": 44, "kr-vs-kp": 3, "tic-tac-toe": 50,
    "qsar-biodeg": 1494, "PhishingWebsites": 4534, "churn": 40701, "madelon": 1485,
    "ozone-level-8hr": 1487, "hill-valley": 1479, "musk": 1116, "gina_agnostic": 1038,
    "Bioresponse": 4134, "clean1": 40665,
}
DATASETS += list(NEW_DATASETS)
SEARCH2 = ["Best-First Search", "Beam Search"]
# separate experiment: SparsePCA with at most this many input columns per component on average
SPARSE_COLUMNS = [10, 5]
OPENML_HOME = os.path.join(ROOT, "rerun", "data_openml")


def load_openml(name):
    import re

    from sklearn.datasets import fetch_openml

    b = fetch_openml(data_id=NEW_DATASETS[name], as_frame=True, parser="auto", data_home=OPENML_HOME)
    X, y = b.data.reset_index(drop=True), b.target.astype(str).reset_index(drop=True)
    assert not X.isna().any().any() and y.nunique() == 2
    counts = y.value_counts()
    labels = sorted(counts.index)
    positive = labels[1] if counts[labels[0]] == counts[labels[1]] else counts.idxmin()
    cols, cat, num = {}, [], []
    for i, c in enumerate(X.columns):
        new = f"a{i}"
        if pd.api.types.is_numeric_dtype(X[c]) and not pd.api.types.is_bool_dtype(X[c]):
            cols[new] = X[c].astype(float)
            num.append(new)
        else:
            v = X[c].astype(str).map(lambda t: re.sub(r"[^0-9A-Za-z_.+-]", "_", t))
            assert v.nunique() == X[c].astype(str).nunique()
            if v.nunique() > 50:
                continue
            cols[new] = v.astype(object)
            cat.append(new)
    df = pd.DataFrame(cols)
    df["target"] = (y == positive).astype(int)
    return df, cat, num


def load_dataset(name):
    """(df, categorical columns, numeric columns) with a clean 0/1 integer target."""
    if name in NEW_DATASETS:
        return load_openml(name)
    if name == "Indoor":
        df, cat, num, _ = getData(name, path=os.path.join(ROOT, "rerun", "data_indoor"))
    else:
        df, cat, num, _ = getData(name, path=os.path.join(CODE, "data"))
    df["target"] = df["target"].astype(int)
    assert set(df["target"].unique()) <= {0, 1}
    return df, cat, num


def input_matrix(df, cat, num):
    """The matrix the reduction methods are given: one-hot categorical + numeric columns.
    Same construction as reduce_dimensionality() in code/methods (minSize=1, so no lumping)."""
    parts = []
    if cat:
        parts.append(OneHotEncoder().fit_transform(df[cat]).toarray())
    if num:
        parts.append(df[num].to_numpy(dtype=float))
    return np.concatenate(parts, axis=1)


# ---------------------------------------------------------------- reduction
def reduce(X, method, k, seed=0, verbose=False):
    """Returns (components DataFrame, reconstruction mse, seconds, epochs or None).

    method: 'PCA', 'SPCA' (the repository's calls, input standardised),
            'AE_std' (auto-encoder on standardised input), 'AE_raw' (auto-encoder on raw input,
            as in the paper), 'AE_shallow' (small auto-encoder, standardised input),
            'UMAP' (umap-learn defaults, standardised input).
    """
    from dimensionality_reduction import reduce_with  # imports tensorflow

    t0 = time.perf_counter()
    epochs = None
    if method in ("PCA", "SPCA"):
        np.random.seed(seed)
        Z, mse = reduce_with(method, X, k, nEpochs=100, verbose=False)
    elif method in ("AE_std", "AE_raw"):
        import contextlib
        import io

        import tensorflow as tf

        name = "auto_encoder" if method == "AE_std" else "auto_encoder_raw"
        with contextlib.redirect_stdout(io.StringIO()):
            Z, mse = reduce_with(name, X, k, nEpochs=100, verbose=False, seed=seed)
        tf.keras.backend.clear_session()
    elif method.startswith("SPCA_c"):
        Z, mse = _sparser_spca(StandardScaler().fit_transform(X), k, int(method[6:]), seed)
    elif method == "AE_shallow":
        Z, mse = _shallow_autoencoder(StandardScaler().fit_transform(X), k, seed)
    elif method == "UMAP":
        os.environ.setdefault("NUMBA_NUM_THREADS", "1")
        import umap

        Xs = StandardScaler().fit_transform(X)
        Z = pd.DataFrame(umap.UMAP(n_components=k, random_state=seed, n_jobs=1).fit_transform(Xs))
        mse = np.nan  # UMAP has no reconstruction
    else:
        raise KeyError(method)
    secs = time.perf_counter() - t0
    attrs = Z.attrs
    Z = Z.astype(float)
    Z.attrs = attrs
    Z.columns = [f"C{i + 1}" for i in range(k)]
    return Z, float(mse), secs, epochs


def _sparser_spca(Xs, k, columns, seed):
    """SparsePCA with the weakest penalty (alpha, steps of sqrt 2) at which a component uses at
    most `columns` input columns on average; empty components are left out of the average.
    Where one step takes all components from too dense to empty, six bisection steps look for a
    penalty in between; if none reaches `columns`, the sparsest non-empty solution is used.
    The loadings are kept in Z.attrs."""
    from sklearn.decomposition import SparsePCA

    def fit(alpha):
        np.random.seed(seed)
        model = SparsePCA(n_components=k, alpha=alpha).fit(Xs)
        used = (model.components_ != 0).sum(1)
        return model, used.any(), used.any() and used[used > 0].mean() <= columns

    lo = best = None
    for alpha in 2 ** np.arange(0, 10, 0.5):
        model, any_used, ok = fit(alpha)
        if ok or not any_used:
            break
        lo, best = alpha, (model, alpha)
    if not ok and lo is not None:
        hi = alpha
        for _ in range(6):
            mid = float(np.sqrt(lo * hi))
            model, any_used, ok = fit(mid)
            if not any_used:
                hi = mid
                continue
            lo, best = mid, (model, mid)
            if ok:
                break
        model, alpha = best
    elif not ok:
        raise ValueError("every component is empty at the weakest penalty")
    Z = pd.DataFrame(model.transform(Xs))
    Z.attrs.update(loadings=model.components_, alpha=alpha)
    return Z, float(np.mean((Xs - model.inverse_transform(Z.to_numpy())) ** 2))


def _shallow_autoencoder(Xs, k, seed):
    """Second auto-encoder: one hidden layer of 64 units on each side, linear code and output
    layers, Adam. Training length as in the repository's network (100 epochs, same early stopping)."""
    import tensorflow as tf
    from tensorflow.keras import layers

    tf.keras.utils.set_random_seed(seed)
    d = Xs.shape[1]
    encoder = tf.keras.Sequential([layers.Input(shape=(d,)), layers.Dense(64, activation="relu"), layers.Dense(k)])
    decoder = tf.keras.Sequential([layers.Input(shape=(k,)), layers.Dense(64, activation="relu"), layers.Dense(d)])
    model = tf.keras.Sequential([encoder, decoder])
    model.compile(optimizer="adam", loss="mse")
    stop = tf.keras.callbacks.EarlyStopping(monitor="loss", patience=75, min_delta=0.0001)
    fit = model.fit(Xs, Xs, epochs=100, callbacks=[stop], verbose=0)
    Z = pd.DataFrame(encoder.predict(Xs, verbose=0))
    tf.keras.backend.clear_session()
    return Z, float(np.min(fit.history["loss"]))


# ---------------------------------------------------------------- searches
def _task(data):
    return ps.SubgroupDiscoveryTask(
        data, ps.BinaryTarget("target", True), ps.create_selectors(data, ignore=["target"]),
        result_set_size=100, depth=2, qf=ps.WRAccQF())


def _ps_run(algo, data):
    t0 = time.perf_counter()
    res = algo.execute(_task(data))
    secs = time.perf_counter() - t0
    frame = res.to_dataframe()
    masks = np.array([np.asarray(sg.covers(data), bool) for sg in frame["subgroup"]]) if len(frame) else \
        np.zeros((0, len(data)), bool)
    return dict(seconds=secs, quality=frame["quality"].to_numpy(float),
                description=[str(s) for s in frame["subgroup"]], masks=masks)


def _beam_run(data):
    t0 = time.perf_counter()
    res = EMM(100, 3, 100, [], data, "target", ensure_diversity=True, prnt_level=False, prnt_seed=False)
    secs = time.perf_counter() - t0
    vals = list(res.get_values())
    masks = np.array([data.eval(as_string(d)).to_numpy(bool) for _, d, _ in vals]) if vals else \
        np.zeros((0, len(data)), bool)
    return dict(seconds=secs, quality=np.array([q for q, _, _ in vals], float),
                description=[as_string(d) for _, d, _ in vals], masks=masks)


SEARCHES = {
    "Best-First Search": lambda d: _ps_run(adjusted_BestFirstSearch(), d),
    "Depth-First Search": lambda d: _ps_run(adjusted_DFS(), d),
    "Apriori": lambda d: _ps_run(adjusted_Apriori(use_numba=False), d),
    "Beam Search": _beam_run,
}


def wracc_from_mask(mask, y):
    n = mask.sum()
    return 0.0 if n == 0 else (n / len(y)) * (y[mask].mean() - y.mean())
