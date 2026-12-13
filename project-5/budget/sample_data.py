"""sample_data.py - October data for one student. PROVIDED - do not modify.

Each row is (amount, category, note) and may be followed by a dict of
keyword arguments for make_expense (date and any tags).
"""

ROWS = [
    (1250.00, "rent", "October rent", {"date": "2026-10-01", "paid_with": "transfer"}),
    (132.40, "food", "groceries", {"date": "2026-10-02", "store": "Trader Joe's"}),
    (34.00, "transport", "MetroCard top-up", {"date": "2026-10-02"}),
    (89.99, "books", "Python Crash Course", {"date": "2026-10-03", "paid_with": "card"}),
    (18.75, "food", "lunch with study group", {"date": "2026-10-05"}),
    (62.00, "fun", "concert ticket", {"date": "2026-10-09", "paid_with": "card"}),
    (97.15, "food", "groceries", {"date": "2026-10-12", "store": "Whole Foods"}),
    (2.90, "transport", "bus", {"date": "2026-10-13"}),
    (45.50, "fun", "dinner out", {"date": "2026-10-16"}),
    (24.00, "other", "phone case", {"date": "2026-10-18"}),
    (110.25, "food", "groceries", {"date": "2026-10-22"}),
    (38.00, "fun", "museum + snacks", {"date": "2026-10-25"}),
]

LIMITS = {"rent": 1250, "food": 350, "transport": 60, "books": 120, "fun": 120}
