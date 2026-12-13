# test_mine.py
# 6 tests, 6 assertions, 0 failures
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
# Mutates: Using a shallow copy of the ledger, 
# doesn't reorder the caller's ledger
def test_largest_does_not_mutate():
    ledger = sample()
    original_ledger = ledger.copy()
    result = largest(ledger, 2)
    assert ledger == original_ledger
    assert len(result) == 2

# Mutates: apply_refund doesn't change the original's tags 

def test_apply_refund():
    e = make_expense(12.35, "Food", "pizza", date="2026-10-01", paid_with="card")
    original_tags = e["tags"].copy()
    refund = apply_refund(e, 5)
    assert e["tags"] == original_tags
    assert refund["tags"]["refunded"] == 5

# apply_refund never goes below 0. Refund more than the amount.

def test_apply_refund_max():
    e = make_expense(10, "food", "pizza")
    refund = apply_refund(e, 5)
    assert refund["amount"] == 5

# build_report forwards **line_options. 
# Call build_report(sample(), currency="EUR ") and 
# assert that "EUR " appears in the text and "$" doesn't.

def test_build_report_currency():
    ledger = sample()
    report = build_report(ledger, currency="EUR ")
    assert "EUR " in report
    assert "$" not in report

# add_many with no expenses
def test_add_many_empty():
    ledger = []
    result = add_many(ledger)
    assert result == 0
    assert len(ledger) == 0

# over_budget respects tolerance
def test_over_budget_tolerance():
    ledger = sample()
    limits = {"food": 14}
    result_default = over_budget(ledger, limits)
    result_with_tolerance = over_budget(ledger, limits, tolerance=0.10)
    assert "food" in result_default
    assert "food" not in result_with_tolerance

