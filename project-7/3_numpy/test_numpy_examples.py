"""Part 3 - testing code that returns NumPy arrays.

Comparing two arrays with == gives an ARRAY of True/False, not one
bool, so `assert a == b` is an error for arrays of length > 1.
Use np.testing helpers, or pytest.approx, instead.
"""
import numpy as np
import pytest

def line_revenue(prices, quantities):
    return np.asarray(prices) * np.asarray(quantities)

def test_line_revenue_exact():
    result = line_revenue([2.0, 3.0], [5, 4])
    np.testing.assert_array_equal(result, [10.0, 12.0])

def test_line_revenue_floats():
    result = line_revenue([0.1, 0.2], [3, 3])
    np.testing.assert_allclose(result, [0.3, 0.6])
    assert result == pytest.approx([0.3, 0.6])      # also works

def test_array_equality_pitfall():
    a = np.array([1, 2, 3])
    with pytest.raises(ValueError):          # "truth value of an array ... is ambiguous"
        assert a == np.array([1, 2, 3])
    assert (a == np.array([1, 2, 3])).all()  # correct: reduce to one bool
