"""records.py - create expense records and manage a ledger.

An *expense* is a dict:
    {"amount": 12.5, "category": "food", "note": "lunch",
     "date": "2026-10-03", "tags": {"paid_with": "card"}}

A *ledger* is a list of expense dicts.
"""

CATEGORIES = ("food", "rent", "transport", "books", "fun", "other")


def make_expense(amount, category, note="", *, date=None, **tags):
    """Return a NEW expense dict.

    amount   -- positive number; stored rounded to 2 decimals as a float
    category -- must be one of CATEGORIES (case-insensitive; stored lowercase)
    note     -- optional short description (default "")
    date     -- keyword-only, optional "YYYY-MM-DD" string (default None)
    **tags   -- any extra keyword arguments, stored in a dict under "tags"

    Raises ValueError if amount <= 0 or the category is unknown.
    """
    # TODO: implement (see the project brief)
    raise NotImplementedError


def add_expense(ledger, expense):
    """Append expense to ledger IN PLACE and return None (like list.append)."""
    # TODO: implement (see the project brief)
    raise NotImplementedError


def add_many(ledger, *expenses):
    """Append any number of expenses to ledger IN PLACE; return how many were added."""
    # TODO: implement (see the project brief)
    raise NotImplementedError


def without_category(ledger, category):
    """Return a NEW list with every expense of the given category removed.

    The caller's ledger is not changed.
    """
    # TODO: implement (see the project brief)
    raise NotImplementedError


def apply_refund(expense, refund):
    """Return a NEW expense dict whose amount is reduced by refund.

    The original expense dict is not changed. The new amount never drops
    below 0.0. A "refunded" entry with the refund amount is added to the
    copy's tags.
    """
    # TODO: implement (see the project brief)
    raise NotImplementedError


if __name__ == "__main__":
    # TODO (Part D): add a short self-test that calls a few functions in this
    # module and prints the results. Run it from the budget_toolkit folder with:
    #     python -m budget.records
    pass
