"""Part 2 - the function under test for our first pytest tests."""


def letter_grade(score):
    """Convert a numeric score (0-100) to a letter grade.

    90 and above -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
    60-69.99 -> "D", below 60 -> "F".
    Scores outside 0..100 are rejected with ValueError.
    """
    if score < 0 or score > 100:
        raise ValueError(f"score must be between 0 and 100, got {score}")
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
