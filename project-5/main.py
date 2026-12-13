"""main.py - the program that ties the budget package together."""

from budget.records import make_expense, add_expense, add_many, without_category, apply_refund
from budget import stats
from budget.report import build_report
from budget.sample_data import ROWS, LIMITS


def load_ledger(rows):
    """Return a NEW ledger built from rows of (amount, category, note, kwargs)."""
    # TODO (Part C): build an empty ledger, then for each row unpack
    # (amount, category, note, extra) and add make_expense(..., **extra) to it.
    ledger = []
    for row in rows:
        amount, category, note, extra = row
        expense = make_expense(amount, category, note, **extra)
        add_expense(ledger, expense)
    return ledger


def main():
    ledger = load_ledger(ROWS)
    print(build_report(ledger, LIMITS, title="October Budget", top=3))

    print()
    print("Late additions:", add_many(ledger,
                                       make_expense(15.0, "food", "coffee beans"),
                                       make_expense(9.99, "fun", "app subscription")),
          "expenses; new total", stats.total(ledger))

    no_rent = without_category(ledger, "rent")
    print("Spending without rent:", stats.total(no_rent),
          f"({len(no_rent)} of {len(ledger)} expenses)")

    book = ledger[3]
    refunded = apply_refund(book, 25)
    print(f"Book refund: {book['amount']} -> {refunded['amount']}, original unchanged: {book['amount'] == 89.99}")

    print("Food or fun:", stats.total(ledger, "food", "fun"))
    print("Biggest fun expense:", stats.largest(ledger, 1, category="fun")[0]["note"])
    print("Over budget with 10% tolerance:", stats.over_budget(ledger, LIMITS, tolerance=0.10))

# guard: run this only when the file is started directly, not when it's imported.
if __name__ == "__main__":
    main()
