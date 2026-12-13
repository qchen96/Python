"""stats.py - summary statistics for a ledger (list of expense dicts)."""

from budget.records import make_expense, add_expense, add_many, without_category, apply_refund

def total(ledger, *categories):
    """Return the total amount spent, rounded to 2 decimals.

    With no categories, sum everything. With one or more categories,
    e.g. total(ledger, "food", "fun"), sum only those categories.
    """
    # TODO: implement (see the project brief)
    # Sum of all amounts. It categories are given - total(ledger,"food","fun") 
    # sum only those. Empty ledger -> 0.
    if not categories:
        return round(sum(expense["amount"] for expense in ledger), 2)
    else:
        return round(sum(expense["amount"] for expense in ledger if expense["category"] in categories), 2)


def by_category(ledger):
    """Return a NEW dict {category:total},mapping each category that appears to its total.

    Values are rounded to 2 decimals. Categories with no expenses are omitted.
    """
    # TODO: implement (see the project brief)
    category_totals = {}
    for expense in ledger:
        category = expense["category"]
        amount = expense["amount"]
        category_totals[category] = round(category_totals.get(category, 0) + amount, 2)
    return category_totals


def largest(ledger, n=3, *, category=None):
    """Return a NEW list of the n largest expenses, biggest first.

    If category is given (keyword-only), consider only that category.
    The caller's ledger is not reordered. use sorted(),not .sort().
    """
    # TODO: implement (see the project brief)
    if category is not None:
        filtered_ledger = [expense for expense in ledger if expense["category"] == category]
    else:
        filtered_ledger = ledger
    largest_expenses = sorted(filtered_ledger, key=lambda x: x["amount"], reverse=True)[:n]
    return largest_expenses


def over_budget(ledger, limits, *, tolerance=0.0):
    """Return a dict {category: amount_over} for categories that exceed their limit.

    limits    -- dict such as {"food": 400, "fun": 100}; categories not in
                 limits are never reported
    tolerance -- keyword-only fraction; a category counts as over only when
                 spent > limit * (1 + tolerance). Default 0.0.
    amount_over is spent - limit, rounded to 2 decimals.
    """
    # TODO: implement (see the project brief)
    over_budget_dict = {}
    for category, limit in limits.items():
        spent = sum(expense["amount"] for expense in ledger if expense["category"] == category)
        if spent > limit * (1 + tolerance):
            over_budget_dict[category] = round(spent - limit, 2)
    return over_budget_dict

# guard: run this only when the file is started directly, not when it's imported.
if __name__ == "__main__":
    # TODO (Part D): add a short self-test that calls a few functions in this
    # module and prints the results. Run it from the budget_toolkit folder with:
    #     python -m budget.stats
    ledger = [make_expense(10,"food"),make_expense(25.5,"fun"),make_expense(4.25,"food"),make_expense(800,"rent")]
    print(f"total: {total(ledger)}")
    print(f"by_category: {by_category(ledger)}")
    print(f"largest: {largest(ledger, 3)}")
    print(f"over_budget: {over_budget(ledger, {'food': 400, 'fun': 100}, tolerance=0.1)}")
    # pass