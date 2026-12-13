"""Part 2 - Bug hunt.

This module contains THREE planted bugs. Do not read it closely yet!
First run the tests:
    cd bug_hunt
    pytest -v
Then use each failure report (and, if you like, print/pdb) to find
and fix the bugs one at a time until every test passes.
"""


def mean(values):
    """Arithmetic mean. Raises ValueError for an empty list."""
    if not values:
        raise ValueError("mean() of empty list")
    return sum(values) / len(values)


def median(values):
    """Middle value of the sorted list (average of the two middle values
    when the list has an even length)."""
    if not values:
        raise ValueError("median() of empty list")
    ordered = sorted(values)
    n = len(ordered)
    mid = n // 2
    if n % 2 == 1:
        return ordered[mid]
    return (ordered[mid] + ordered[mid + 1]) / 2


def value_range(values):
    """Largest value minus smallest value."""
    return max(values) - min(values[1:])


def count_above(values, threshold):
    """How many values are strictly greater than threshold."""
    return len([v for v in values if v >= threshold])
