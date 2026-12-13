# Testing, Debugging & Intro to Data Analysis — Companion Files

CS661 Python Programming · Pace University · Prof. Lixin Tao

Every code example in the tutorial is here, ready to run. Work through
the folders in order; each one matches a Part of the tutorial.

| Folder / file | Tutorial part | What's inside |
|---|---|---|
| `check_setup.py` | Part 0 | Run first: checks Python + numpy, pandas, matplotlib, pytest |
| `1_debugging/` | Part 1 | Syntax/runtime/logic errors, tracebacks, print & logging, assert, raise/except, pdb |
| `2_testing/` | Part 2 | pytest basics, approx, raises, parametrize, fixtures, tmp_path, TDD |
| `2_testing/bug_hunt/` | Part 2 | A module with 3 planted bugs + correct tests (tests FAIL on purpose) |
| `3_numpy/` | Part 3 | NumPy basics, a speed test, testing array results |
| `4_pandas/` | Part 4 | Series/DataFrame, exploring, selecting, cleaning, types, groupby |
| `5_matplotlib/` | Part 5 | Line, bar, histogram, scatter, multi-panel, pandas `.plot()` |
| `6_guided_build/` | Part 6 | Messy sales CSV, explore script, finished `sales_analysis.py` + 24 tests |
| `6_guided_build/debug_challenge/` | Part 6, Stage 5 | Module with 4 planted bugs + correct tests (tests FAIL on purpose) |
| `7_project/` | Part 7 | Mini-project data (`cafe_orders_messy.csv`) and starter files |
| `exercises/` | Part 8 | Practice exercises 1-5 (starter files) |
| `solutions/` | Part 8 | Worked solutions for exercises 1-5 (try first!) |
| `notebook_companion.ipynb` | Parts 3-5 | Same NumPy/pandas/matplotlib examples for Colab / VS Code notebooks |

## Quick start

```bash
# 1. activate your virtual environment first (see Part 0 of the tutorial)
python -m pip install numpy pandas matplotlib pytest
python check_setup.py

# 2. always cd INTO a folder before running its files (they open data files by name)
cd 2_testing
python -m pytest -v
```

Use `python -m pytest` rather than plain `pytest`: it guarantees pytest runs
with the same Python (and the same installed packages) as your scripts.
On macOS/Linux type `python3` wherever this guide says `python`, unless your
virtual environment is active.
