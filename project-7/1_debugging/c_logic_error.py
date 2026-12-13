"""
Part 1 - Example C: a LOGIC error.

No crash, no traceback -- the program runs to the end and prints an
answer. The answer is just WRONG. Logic errors are the hardest bugs to
find because Python cannot detect them: only *you* know what the right
answer should be. That is exactly why we write tests (Part 2).

Run:   python c_logic_error.py
"""


def average(numbers):
    """Return the arithmetic mean of a list of numbers."""
    total = 0
    for n in numbers:
        total += n
    return total/len(numbers)     # BUG: should divide by len(numbers)


scores = [80, 90, 100]
print("Average score:", average(scores))   # prints 135.0 -- expected 90.0
