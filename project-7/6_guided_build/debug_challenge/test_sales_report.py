"""Correct tests for sales_report_buggy.py -- do not change these."""
import pandas as pd
import pytest

from sales_report_buggy import (clean_price, keep_valid_quantities,
                                monthly_revenue, revenue_by)


@pytest.fixture
def sales():
    return pd.DataFrame({
        "category": ["Home", "Office", "Home", "Office"],
        "month":    ["2026-01", "2026-01", "2026-02", "2026-02"],
        "quantity": [1, 3, 2, 0],
        "revenue":  [50.0, 30.0, 100.0, 0.0],
    })


def test_clean_price_plain():
    assert clean_price("$24.99") == 24.99


def test_clean_price_with_thousands_separator():
    assert clean_price("$1,249.00") == 1249.0


def test_zero_quantity_is_removed(sales):
    kept = keep_valid_quantities(sales)
    assert (kept["quantity"] > 0).all()
    assert len(kept) == 3


def test_revenue_by_is_highest_first(sales):
    totals = revenue_by(sales, "category")
    assert list(totals.index) == ["Home", "Office"]
    assert totals["Home"] == 150.0


def test_monthly_revenue_is_a_total(sales):
    monthly = monthly_revenue(sales)
    assert monthly["2026-01"] == 80.0
    assert monthly["2026-02"] == 100.0
