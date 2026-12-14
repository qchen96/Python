"""stats.py - summary statistics for a ledger (list of expense dicts)."""


def total(ledger, *categories):
    """Return the total amount spent, rounded to 2 decimals.

    With no categories, sum everything. With one or more categories,
    e.g. total(ledger, "food", "fun"), sum only those categories.
    """
    # TODO: implement (see the project brief)
    raise NotImplementedError


def by_category(ledger):
    """Return a NEW dict mapping each category that appears to its total.

    Values are rounded to 2 decimals. Categories with no expenses are omitted.
    """
    # TODO: implement (see the project brief)
    raise NotImplementedError


def largest(ledger, n=3, *, category=None):
    """Return a NEW list of the n largest expenses, biggest first.

    If category is given (keyword-only), consider only that category.
    The caller's ledger is not reordered.
    """
    # TODO: implement (see the project brief)
    raise NotImplementedError


def over_budget(ledger, limits, *, tolerance=0.0):
    """Return a dict {category: amount_over} for categories that exceed their limit.

    limits    -- dict such as {"food": 400, "fun": 100}; categories not in
                 limits are never reported
    tolerance -- keyword-only fraction; a category counts as over only when
                 spent > limit * (1 + tolerance). Default 0.0.
    amount_over is spent - limit, rounded to 2 decimals.
    """
    # TODO: implement (see the project brief)
    raise NotImplementedError


if __name__ == "__main__":
    # TODO (Part D): add a short self-test that calls a few functions in this
    # module and prints the results. Run it from the budget_toolkit folder with:
    #     python -m budget.stats
    pass
