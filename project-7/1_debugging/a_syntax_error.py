"""
Part 1 - Example A: a SYNTAX error.

Python reads (parses) the whole file BEFORE running any of it.
If the code breaks Python's grammar rules, nothing runs at all --
not even the first print() below.

Run:   python a_syntax_error.py
Then fix the missing colon on the `if` line and run it again.
"""

print("Starting the program...")   # never printed while the error exists

temperature = 31

if temperature > 30:           # <-- BUG: missing colon ':' at the end
    print("It's hot today!")
