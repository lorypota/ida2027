# Dimensionality Reduction in Subgroup Discovery

Code and results of our submission to IDA 2027.

- `code/` - copy of https://github.com/WouterFeijen/Interpretable-Subgroup-Discovery (commit 3a2e237), with fixes.
- `rerun/` - the experiments on the fixed code: `runner.py` runs them, `verify.py` checks the pipeline against the saved results of the original runs, `analyze.py` builds the tables in `rerun/out/` (start with `summary.md`).

Setup and run:

    uv sync
    uv run rerun/verify.py
    uv run rerun/runner.py           # 22 datasets; the 16 from OpenML are downloaded on first use
    uv run rerun/analyze.py
    uv run rerun/tables.py           # the two tables of the paper and the statistical comparison
