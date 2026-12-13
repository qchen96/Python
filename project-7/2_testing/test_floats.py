"""Part 2 - why floats need pytest.approx.

Computers store most decimal fractions approximately, so
0.1 + 0.2 is 0.30000000000000004, not exactly 0.3.
"""
import pytest


def test_float_equality_surprise():
    # This is how Python really behaves -- the == comparison is False:
    assert (0.1 + 0.2 == 0.3) is False


def test_float_with_approx():
    assert 0.1 + 0.2 == pytest.approx(0.3)


def test_sales_tax_with_approx():
    price = 19.99
    tax_rate = 0.08875            # NYC sales tax
    assert price * (1 + tax_rate) == pytest.approx(21.76, abs=0.01)


def test_approx_works_on_lists_too():
    assert [0.1 + 0.2, 0.2 + 0.4] == pytest.approx([0.3, 0.6])
