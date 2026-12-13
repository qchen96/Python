"""Tests for stats_buggy.py -- these tests are CORRECT; the module is not."""
import pytest

from stats_buggy import count_above, mean, median, value_range


def test_mean():
    assert mean([2, 4, 6]) == 4


def test_mean_empty_list_raises():
    with pytest.raises(ValueError):
        mean([])


def test_median_odd_length():
    assert median([5, 1, 3]) == 3


def test_median_even_length():
    assert median([4, 1, 3, 2]) == 2.5


def test_value_range():
    assert value_range([3, 9, 4]) == 6


def test_value_range_when_smallest_is_first():
    assert value_range([1, 9, 4]) == 8


def test_count_above_is_strict():
    assert count_above([10, 20, 30], 20) == 1
