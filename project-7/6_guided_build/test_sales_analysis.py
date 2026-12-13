"""
Guided build - tests for sales_analysis.py.

The tests build tiny DataFrames by hand instead of reading
sales_data_messy.csv, so:
  * every expected answer can be worked out on paper,
  * the tests stay fast, and
  * editing the CSV can never break (or silently "fix") a test.

Run (from this folder):   python -m pytest -v
"""
import math

import pandas as pd
import pytest

from sales_analysis import (clean_price, clean_sales, monthly_revenue,
                            normalize_category, plot_bar, price_outliers,
                            quality_report, revenue_by, summary, top_products)


# ------------------------------------------------------------ fixtures
@pytest.fixture
def raw_df():
    """Six raw rows, each one exercising a different cleaning rule."""
    return pd.DataFrame({
        "order_id":   [1, 1, 2, 3, 4, 5],
        "order_date": ["2026-01-05", "2026-01-05", "2026-01-20",
                       "2026-02-03", "2026-02-10", "2026-02-11"],
        "product":    ["Mouse", "Mouse", "Mouse", "Lamp", "Lamp", "Lamp"],
        "category":   ["Electronics", "Electronics", " electronics", "HOME", "Home", "Home"],
        "region":     ["North", "North", None, "South", "South", "East"],
        "unit_price": ["$20.00", "$20.00", None, "10", "10", "10"],
        "quantity":   ["2", "2", "3", "1", "N/A", "-4"],
    })


@pytest.fixture
def clean_df(raw_df):
    return clean_sales(raw_df)


# ------------------------------------------------------------ clean_price
@pytest.mark.parametrize("raw, expected", [
    ("24.99", 24.99),
    ("$24.99", 24.99),
    ("$1,249.00", 1249.0),
    ("  7 ", 7.0),
    (5, 5.0),
])
def test_clean_price_valid(raw, expected):
    assert clean_price(raw) == pytest.approx(expected)


@pytest.mark.parametrize("raw", [None, "", "N/A", float("nan")])
def test_clean_price_invalid_becomes_nan(raw):
    assert math.isnan(clean_price(raw))


# ------------------------------------------------------- normalize_category
def test_normalize_category():
    assert normalize_category("  electronics ") == "Electronics"
    assert normalize_category("HOME") == "Home"


# ------------------------------------------------------------ quality_report
def test_quality_report_counts_problems(raw_df):
    report = quality_report(raw_df)
    assert report["rows"] == 6
    assert report["duplicate_rows"] == 1
    assert report["missing"] == {"region": 1, "unit_price": 1}
    assert report["bad_quantity"] == 2          # "N/A" and -4


def test_quality_report_does_not_change_input(raw_df):
    before = raw_df.copy()
    quality_report(raw_df)
    pd.testing.assert_frame_equal(raw_df, before)


# ------------------------------------------------------------ clean_sales
def test_clean_keeps_only_valid_rows(clean_df):
    # 6 raw rows - 1 duplicate - 1 'N/A' qty - 1 negative qty = 3
    assert list(clean_df["order_id"]) == [1, 2, 3]


def test_clean_fills_missing_price_with_product_median(clean_df):
    row = clean_df[clean_df["order_id"] == 2].iloc[0]
    assert row["unit_price"] == 20.0            # Mouse's other price


def test_clean_fixes_category_and_region(clean_df):
    assert set(clean_df["category"]) == {"Electronics", "Home"}
    assert clean_df.loc[clean_df["order_id"] == 2, "region"].item() == "Unknown"


def test_clean_adds_revenue_and_month(clean_df):
    assert list(clean_df["revenue"]) == [40.0, 60.0, 10.0]
    assert list(clean_df["month"]) == ["2026-01", "2026-01", "2026-02"]


def test_clean_result_has_no_gaps_or_duplicates(clean_df):
    assert clean_df.isna().sum().sum() == 0
    assert clean_df.duplicated().sum() == 0
    assert (clean_df["quantity"] > 0).all()


def test_clean_does_not_modify_raw(raw_df):
    before = raw_df.copy()
    clean_sales(raw_df)
    pd.testing.assert_frame_equal(raw_df, before)


# ------------------------------------------------------------ analysis
def test_revenue_by_category(clean_df):
    totals = revenue_by(clean_df, "category")
    assert totals.to_dict() == {"Electronics": 100.0, "Home": 10.0}
    assert list(totals.index) == ["Electronics", "Home"]       # highest first


def test_monthly_revenue_in_calendar_order(clean_df):
    monthly = monthly_revenue(clean_df)
    assert list(monthly.index) == ["2026-01", "2026-02"]
    assert list(monthly.values) == [100.0, 10.0]


def test_top_products_limits_to_n(clean_df):
    assert list(top_products(clean_df, n=1).index) == ["Mouse"]


def test_summary(clean_df):
    assert summary(clean_df) == {"orders": 3, "units": 6, "revenue": 110.0,
                                 "average_order_value": 36.67}


def test_price_outliers_flags_only_the_odd_one():
    df = pd.DataFrame({"product": ["Monitor"] * 4,
                       "unit_price": [199.99, 199.99, 199.99, 1199.94]})
    flagged = price_outliers(df)
    assert list(flagged["unit_price"]) == [1199.94]


# ------------------------------------------------------------ charts
def test_plot_bar_creates_png(tmp_path):
    out = tmp_path / "chart.png"
    plot_bar(pd.Series({"A": 3, "B": 5}), "Test", "Value", out)
    assert out.exists() and out.stat().st_size > 0
