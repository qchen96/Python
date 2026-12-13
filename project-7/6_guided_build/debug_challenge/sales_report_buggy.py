"""
Guided build - Stage 5: Debugging challenge.

A teammate wrote this small report module. It runs without crashing
and prints numbers that LOOK reasonable -- but it contains FOUR bugs.
The tests in test_sales_report.py are correct.

Your job:
  1. Run   python -m pytest -v        and read every failure report.
  2. For each failure, form a hypothesis, then confirm it with a print(),
     an assert, or the debugger (add breakpoint() inside the function and
     run   python -m pytest -k <test name> -s ).
  3. Fix ONE bug at a time and re-run the tests after each fix.
Stop when all tests pass. Then write down what each bug was.
"""
import pandas as pd


def clean_price(value):
    """'$1,249.00' -> 1249.0; anything unparseable -> NaN."""
    if pd.isna(value):
        return float("nan")
    text = str(value).strip().replace("$", "")
    try:
        return float(text)
    except ValueError:
        return float("nan")


def keep_valid_quantities(df):
    """Keep only rows whose quantity is a positive number."""
    qty = pd.to_numeric(df["quantity"], errors="coerce")
    return df[qty >= 0].copy()


def revenue_by(df, column):
    """Total revenue per value of `column`, highest first."""
    return df.groupby(column)["revenue"].sum().sort_values()


def monthly_revenue(df):
    """Total revenue per month."""
    return df.groupby("month")["revenue"].mean()
