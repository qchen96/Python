"""Part 2 - Test-Driven Development (TDD) worked example.

parse_price() was written test-first: each test in test_price_utils.py
was added BEFORE the code that makes it pass (red -> green -> refactor).
"""


def parse_price(text):
    """Turn price text such as '$1,299.99', ' 24.5 ' or '7' into a float.

    Raises ValueError for empty or non-numeric text.
    """
    cleaned = str(text).strip().replace("$", "").replace(",", "")
    if cleaned == "":
        raise ValueError("price text is empty")
    try:
        return float(cleaned)
    except ValueError:
        raise ValueError(f"not a valid price: {text!r}") from None
