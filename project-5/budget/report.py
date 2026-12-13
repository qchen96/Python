"""report.py - build a printable text report from a ledger."""

from budget.stats import by_category, largest, over_budget, total


def format_line(label, amount, *, width=24, currency="$"):
    """Return one aligned report line, e.g. 'food, $123.45'."""
    # the label is left-aligned in a field of width characters, 
    # the currency,the amount is right-aligned in 9 characters 
    # with thousands separators.

      # TODO: implement (see the project brief)

    return f"{label:<{width}}{currency}{amount:>9,.2f}"
    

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
    report_lines = []

    # Add the title
    report_lines.append(f"{title}")
    report_lines.append("-" * len(title))

    # Add the top expenses
    for category, amount in by_category(ledger).items():
        report_lines.append(format_line(category, amount, **line_options))
    report_lines.append("\nTop expenses:")
    for expense in largest(ledger, top):
        report_lines.append(format_line(expense["category"], expense["amount"], **line_options))
    # Add the total 
    report_lines.append("\nTOTAL:")
    report_lines.append(format_line("TOTAL", total(ledger), **line_options))

    # Add the over-budget section if limits are provided
    if limits:
        over_budget_items = over_budget(ledger, limits)
        if over_budget_items:
            report_lines.append("\nOver budget:")
            for category, amount in over_budget_items.items():
                report_lines.append(format_line(category, amount,**line_options))

    return "\n".join(report_lines)

# guard: run this only when the file is started directly, not when it's imported.
if __name__ == "__main__":
    # TODO (Part D): add a short self-test that calls a few functions in this
    # module and prints the results. Run it from the budget_toolkit folder with:
    #     python -m budget.report
    
    f = format_line("food", 123.45)
    b =build_report([{"amount": 10, "category": "food"}, {"amount": 25.5, "category": "fun"}, {"amount": 4.25, "category": "food"}, {"amount": 800, "category": "rent"}], {"food": 400, "fun": 100}, title="October Budget", top=3)
   
    print(f"a line: {f}")
    print(f"report:\n{b}")
    # pass
