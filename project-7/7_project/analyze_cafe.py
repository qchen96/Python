"""
Mini-Project starter -- analyze_cafe.py

Replace this docstring with ONE paragraph that summarizes what your
cleaning step removes or changes, and WHY (see the project spec).

Run:   python analyze_cafe.py
Test:  python -m pytest -v
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def load_and_clean(path_or_df):
    """Return a NEW, cleaned DataFrame.

    Accepts a file path (str) or an already-loaded DataFrame -- accepting a
    DataFrame is what lets your tests pass in tiny hand-made data.
    TODO: drop duplicates; fix price text; handle missing prices; drop rows
          with unusable quantities; tidy menu_category and payment text;
          add 'month' and 'revenue' columns.
    """
    raw = (pd.read_csv(path_or_df)
           if isinstance(path_or_df, (str, Path)) else path_or_df)
    df = raw.drop_duplicates().copy()
    # TODO: the rest of your cleaning rules
    return df.reset_index(drop=True)


def revenue_by(df, column):
    """TODO: total revenue per value of `column`, highest first (a Series)."""
    raise NotImplementedError


def summary_stats(df):
    """TODO: return a summary of price, quantity and revenue (hint: describe())."""
    raise NotImplementedError


# TODO: at least one more analysis function, e.g. payment_share(df) or best_sellers(df, n)


def plot_revenue_by_category(df, path="revenue_by_category.png"):
    """TODO: bar chart saved to `path`; return the path."""
    raise NotImplementedError


# TODO: a second chart function (e.g. monthly revenue line chart, or a histogram)


def main():
    df = load_and_clean(Path(__file__).with_name("cafe_orders_messy.csv"))
    print(f"{len(df)} rows after cleaning")
    # TODO: print a summary and save both charts


if __name__ == "__main__":
    main()
