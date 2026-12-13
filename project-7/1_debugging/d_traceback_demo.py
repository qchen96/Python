"""
Part 1 - Example D: reading a traceback.

main() calls build_receipt(), which calls line_total(). The bug is in
the data (one item has no 'qty' key), but the crash happens three
calls deep. Run it and read the traceback from the BOTTOM up:

  1. Last line: the exception type and message   -> WHAT went wrong
  2. The frame just above it: file, line, code   -> WHERE it went wrong
  3. Frames higher up: the chain of calls        -> HOW we got there

Run:   python d_traceback_demo.py
"""

cart = [
    {"name": "Notebook", "price": 3.25, "qty": 4},
    {"name": "Stapler",  "price": 4.50,"qty": 10}
]

def line_total(item):
    return item["price"] * item["qty"]

def build_receipt(items):
    lines = []
    for item in items:
        lines.append(f"{item['name']:<10} ${line_total(item):>7.2f}")
    return lines


def main():
    for line in build_receipt(cart):
        print(line)


main()
