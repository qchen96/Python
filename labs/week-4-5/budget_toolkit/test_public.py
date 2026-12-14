"""test_public.py - PUBLIC tests for the Budget Toolkit project.

Run from the budget_toolkit folder:
    pytest -q test_public.py

Passing every public test does NOT guarantee full marks: the instructor
runs additional tests on the same functions (see the rubric).
"""
import pytest

from budget.records import make_expense, add_expense, add_many, without_category, apply_refund
from budget.stats import total, by_category, largest, over_budget
from budget.report import format_line, build_report


def sample():
    return [
        make_expense(10, "food", "lunch"),
        make_expense(25.5, "fun", "movie"),
        make_expense(4.25, "food", "coffee"),
        make_expense(800, "rent", "October"),
    ]


# ---------- records.py ----------
def test_make_expense_fields():
    e = make_expense(12.345, "Food", "pizza", date="2026-10-01", paid_with="card")
    assert e == {"amount": 12.35, "category": "food", "note": "pizza",
                 "date": "2026-10-01", "tags": {"paid_with": "card"}}


def test_make_expense_defaults():
    e = make_expense(5, "other")
    assert e["note"] == "" and e["date"] is None and e["tags"] == {}


def test_make_expense_rejects_bad_input():
    with pytest.raises(ValueError):
        make_expense(0, "food")
    with pytest.raises(ValueError):
        make_expense(5, "travel")


def test_add_expense_mutates_and_returns_none():
    ledger = []
    assert add_expense(ledger, make_expense(1, "food")) is None
    assert len(ledger) == 1


def test_add_many_counts():
    ledger = []
    assert add_many(ledger, make_expense(1, "food"), make_expense(2, "fun")) == 2
    assert len(ledger) == 2


def test_without_category_returns_new_list():
    ledger = sample()
    result = without_category(ledger, "food")
    assert len(result) == 2 and len(ledger) == 4


def test_apply_refund_does_not_change_original():
    e = make_expense(50, "books")
    r = apply_refund(e, 20)
    assert r["amount"] == 30.0 and e["amount"] == 50.0


# ---------- stats.py ----------
def test_total_all_and_selected():
    ledger = sample()
    assert total(ledger) == 839.75
    assert total(ledger, "food") == 14.25
    assert total(ledger, "food", "fun") == 39.75


def test_by_category():
    assert by_category(sample()) == {"food": 14.25, "fun": 25.5, "rent": 800.0}


def test_largest_default_and_category():
    ledger = sample()
    assert [e["amount"] for e in largest(ledger)] == [800.0, 25.5, 10.0]
    assert [e["amount"] for e in largest(ledger, 1, category="food")] == [10.0]


def test_over_budget():
    assert over_budget(sample(), {"food": 10, "fun": 30}) == {"food": 4.25}


# ---------- report.py ----------
def test_format_line():
    assert format_line("food", 1234.5) == "food                    $ 1,234.50"


def test_build_report_has_total_line():
    text = build_report(sample(), title="Test")
    assert text.splitlines()[0] == "Test"
    assert "TOTAL                   $   839.75" in text
