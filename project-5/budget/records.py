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
    if amount <= 0:
        raise ValueError("Amount must be a positive number.")
    if category.lower() not in CATEGORIES:
        raise ValueError("Invalid category.")
    return {
        "amount": round(float(amount), 2),
        "category": category.lower(),
        "note": note,
        "date": date,
        "tags": tags
    }


def add_expense(ledger, expense):
    """Append expense to ledger IN PLACE and return None (like list.append)."""
    # TODO: implement (see the project brief)
    if not isinstance(expense, dict):
        raise ValueError("Expense must be a dictionary.")
    if "amount" not in expense or "category" not in expense:
        raise ValueError("Expense must have 'amount' and 'category' keys.")
    ledger.append(expense)
    return None


def add_many(ledger, *expenses):
    """Append any number of expenses to ledger IN PLACE; return how many were added."""
    # TODO: implement (see the project brief)
    for expense in expenses:
        add_expense(ledger, expense)
    
    return len(expenses)


def without_category(ledger, category):
    """Return a NEW list with every expense of the given category removed.

    The caller's ledger is not changed.
    """
    # TODO: implement (see the project brief)
    new_ledger = []
    for expense in ledger:
        if expense["category"] != category:
            new_ledger.append(expense)
    return new_ledger


def apply_refund(expense, refund):
    """Return a NEW expense dict whose amount is reduced by refund.

    The original expense dict is not changed. The new amount never drops
    below 0.0. A "refunded" entry with the refund amount is added to the
    copy's tags.
    """
    # TODO: implement (see the project brief)
  
    new_amount = round(max(expense["amount"] - refund, 0.0), 2)
    new_tags = expense["tags"].copy()
    new_tags["refunded"] = refund
    return {
        "amount": new_amount,
        "category": expense["category"],
        "note": expense["note"],
        "date": expense["date"],
        "tags": new_tags
    }

# guard: run this only when the file is started directly, not when it's imported.
if __name__ == "__main__":
    # TODO (Part D): add a short self-test that calls a few functions in this
    # module and prints the results. Run it from the budget_toolkit folder with:
    #     python -m budget.records

    e = make_expense(12.345, "Food", "pizza", date="2026-10-01", paid_with="card")
    print(f"Original expense amount: {e['amount']}")
    print(f"Original expense tags: {e['tags']}")

    ledger = []
    add_expense(ledger, make_expense(20, "rent", "October rent"))
    add_many(ledger, make_expense(5, "fun", "movie"), make_expense(15, "food", "dinner"))
    new_ledger = without_category(ledger, "food")

    r = apply_refund(e,5)
    print(f"Refunded expense amount: {r['amount']}")
    
    print(f"Refunded expense tags: {r['tags']}")
    print("All tests passed!")
   