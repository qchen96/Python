"""Part 2 - tests for parse_price(), in the order they were written (TDD)."""
import pytest

from price_utils import parse_price


def test_plain_number():                 # cycle 1
    assert parse_price("24.99") == 24.99


def test_dollar_sign():                  # cycle 2
    assert parse_price("$24.99") == 24.99


def test_thousands_separator():          # cycle 3
    assert parse_price("$1,299.99") == 1299.99


def test_surrounding_spaces():           # cycle 4
    assert parse_price("  7.50 ") == 7.5


def test_whole_number_becomes_float():   # cycle 5
    result = parse_price("7")
    assert result == 7.0
    assert isinstance(result, float)


@pytest.mark.parametrize("bad", ["", "   ", "N/A", "twelve"])
def test_bad_text_raises_value_error(bad):   # cycle 6
    with pytest.raises(ValueError):
        parse_price(bad)
