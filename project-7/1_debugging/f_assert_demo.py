"""
Part 1 - Example F: assert as a built-in sanity check.

    assert <condition>, "message shown if the condition is False"

If the condition is True, nothing happens. If it is False, Python
raises AssertionError with your message -- immediately, at the place
where your assumption broke, instead of letting a bad value flow on
and cause a confusing error (or a silently wrong answer) later.

Run:   python f_assert_demo.py
"""


def average(numbers):
    assert len(numbers) > 0, "average() needs at least one number"
    return sum(numbers) / len(numbers)


def percent(part, whole):
    result = part / whole * 100
    # A percentage of a part of a whole must be between 0 and 100.
    assert 0 <= result <= 100, f"percent out of range: {result}"
    return result

print(average([70, 80, 90]))       # 80.0
print(percent(30, 120))            # 25.0
print(round(percent(110, 120)),2)           # AssertionError: percent out of range: 108.33...
