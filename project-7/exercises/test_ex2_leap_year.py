"""Exercise 2 - write your tests here, then run:  python -m pytest test_ex2_leap_year.py -v"""
import pytest

from ex2_leap_year import is_leap_year


@pytest.mark.parametrize("year, expected", [
    (2024, True),   # divisible by 4
    (2023, False),  # not divisible by 4
    (1900, False),  # divisible by 100 but not 400
    (2000, True),   # divisible by 400
])
def test_is_leap_year(year, expected):
    assert is_leap_year(year) is expected
