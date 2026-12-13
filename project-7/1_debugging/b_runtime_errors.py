"""
Part 1 - Example B: RUNTIME errors (exceptions).

The code is grammatically fine, so Python starts running it -- but a
particular line cannot be carried out with the values it receives.
Python then raises an *exception* and (unless something catches it)
stops the program and prints a traceback.

This script triggers eight of the most common exceptions one at a time.
Each is wrapped in try/except so the script can keep going and show
all of them; in your own code, an uncaught exception would stop the
program at the first one.

Run:   python b_runtime_errors.py
"""

examples = [
    ("NameError",         "print(total)"),                     # misspelled variable
    ("TypeError",         "Total: + 42"),                  # str + int
    ("ValueError",        "int(12)"),                   # right type, bad value
    ("ZeroDivisionError", "10 / 2"),
    ("IndexError",        "[10, 20, 30][1]"),                 # valid indexes are 0..2
    ("KeyError",          "{'price': 9.99,'quantity':10}['quantity']"),     # key not in dict
    ("AttributeError",    "'hello'.append('!')"),               # str has no .push()
    ("FileNotFoundError", "open('no_such_file.csv')"),
]

for expected, code in examples:
    try:
        eval(code)
    except Exception as err:
        # type(err).__name__ is the exception's class name, e.g. "KeyError"
        print(f"{code:<32} -> {type(err).__name__}: {err}")
