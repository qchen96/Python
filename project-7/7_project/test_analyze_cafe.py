"""Mini-Project starter tests -- grow this to at least three real tests.
Run:  python -m pytest -v"""
import pandas as pd
import pytest

from analyze_cafe import load_and_clean


@pytest.fixture
def raw():
    """A tiny raw DataFrame you can reason about on paper. Add rows that
    exercise each of your cleaning rules."""
    return pd.DataFrame({
        "order_id": [1, 1, 2],
        "order_date": ["2026-01-02", "2026-01-02", "2026-01-09"],
        "item": ["Latte", "Latte", "Bagel"],
        "menu_category": ["Coffee", "Coffee", "bakery "],
        "price": ["$4.75", "$4.75", "2.95"],
        "quantity": ["2", "2", "1"],
        "payment": ["Card", "Card", "cash"],
    })


def test_duplicates_are_removed(raw):
    assert len(load_and_clean(raw)) == 2

# TODO: test that prices become numbers, that bad quantities are dropped,
#       that revenue_by() returns the totals you computed by hand, ...
