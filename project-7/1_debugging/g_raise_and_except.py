"""
Part 1 - Example G: raising and catching your own exceptions.

assert is for *your own* assumptions while developing.
For bad input coming from users or files, raise a proper exception
(usually ValueError or TypeError) with a clear message. The caller can
then decide what to do with try/except.

Run:   python g_raise_and_except.py
"""


def parse_quantity(text):
    """Convert text like ' 12 ' to the int 12. Reject negatives and junk."""
    try:
        qty = int(text)                     # may raise ValueError itself
    except ValueError:
        raise ValueError(f"quantity must be a whole number, got {text!r}")
    if qty < 0:
        raise ValueError(f"quantity cannot be negative, got {qty}")
    return qty


for raw in [" 12 ", "N/A", "-3", "7"]:
    try:
        print(f"{raw!r:>7} -> {parse_quantity(raw)}")
    except ValueError as err:
        print(f"{raw!r:>7} -> rejected: {err}")
    finally:
        pass    # 'finally' always runs -- handy for closing files/connections
