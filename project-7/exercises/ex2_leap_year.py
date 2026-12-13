"""
Exercise 2 (writing tests): is_leap_year() below has a bug.

The real rule (Gregorian calendar):
  * a year divisible by 4 is a leap year,
  * EXCEPT a year divisible by 100 is NOT,
  * EXCEPT a year divisible by 400 IS.
  So 2024 -> True, 2023 -> False, 1900 -> False, 2000 -> True.

Do NOT fix the function first. Instead, open test_ex2_leap_year.py and
write tests (use @pytest.mark.parametrize) that cover every rule.
At least one of your tests should FAIL -- that failing test is your
proof that the bug exists. THEN fix the function and watch all tests pass.
"""

def is_leap_year(year):
    if year % 400 == 0:
        return True
    if year % 4 == 0:
        return True
    return False
