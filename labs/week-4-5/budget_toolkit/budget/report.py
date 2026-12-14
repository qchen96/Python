"""report.py - build a printable text report from a ledger."""

from budget.stats import by_category, largest, over_budget, total


def format_line(label, amount, *, width=24, currency="$"):
    """Return one aligned report line, e.g. 'food                    $   123.45'.

    width and currency are keyword-only.
    """
    # TODO: implement (see the project brief)
    raise NotImplementedError


def build_report(ledger, limits=None, *, title="Monthly Report", top=3, **line_options):
    """Return the whole report as one string (lines joined with newlines).

    limits        -- optional dict of category limits; if given, an
                     "Over budget" section is added
    title         -- keyword-only report title
    top           -- keyword-only number of largest expenses to list
    **line_options -- forwarded unchanged to every format_line() call
                     (for example width=30 or currency="EUR ")
    """
    # TODO: implement (see the project brief)
    raise NotImplementedError


if __name__ == "__main__":
    # TODO (Part D): add a short self-test that calls a few functions in this
    # module and prints the results. Run it from the budget_toolkit folder with:
    #     python -m budget.report
    pass
