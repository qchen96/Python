"""Part 2 - first pytest tests.

Run from THIS folder:
    pytest test_grades.py -v
"""
import pytest

from grades import letter_grade


# --- 1. Typical values: one from the middle of each grade band ----------
def test_typical_scores():
    assert letter_grade(95) == "A"
    assert letter_grade(85) == "B"
    assert letter_grade(75) == "C"
    assert letter_grade(65) == "D"
    assert letter_grade(30) == "F"


# --- 2. Boundary values: exactly on, and just below, each cut-off -------
def test_boundaries_between_a_and_b():
    assert letter_grade(90) == "A"       # exactly on the boundary
    assert letter_grade(89.99) == "B"    # just below it


def test_extreme_valid_scores():
    assert letter_grade(100) == "A"
    assert letter_grade(0) == "F"


# --- 3. Invalid input: the function must raise ValueError ---------------
def test_negative_score_is_rejected():
    with pytest.raises(ValueError):
        letter_grade(-5)


def test_score_above_100_is_rejected_with_message():
    with pytest.raises(ValueError, match="between 0 and 100"):
        letter_grade(101)


# --- 4. Parametrize: one test function, many input/expected pairs -------
@pytest.mark.parametrize(
    "score, expected",
    [
        (80, "B"), (79.99, "C"),
        (70, "C"), (69.99, "D"),
        (60, "D"), (59.99, "F"),
    ],
)
def test_all_other_boundaries(score, expected):
    assert letter_grade(score) == expected
