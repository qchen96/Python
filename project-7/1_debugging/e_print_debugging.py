"""
Part 1 - Example E: print debugging, done well.

The f-string "=" specifier (Python 3.8+) prints both the expression
and its value:  print(f"{x=}")  ->  x=42
That makes debug output self-labelling, so you never wonder which
number is which.

The function below should apply a 10% discount to orders of $100 or
more -- but the customer with a $100.00 order gets no discount.
The debug prints show why.

Run:   python e_print_debugging.py
"""


def final_price(subtotal):
    rate = 0.10 if subtotal > 100 else 0.0      # BUG: should be >=
    print(f"DEBUG {subtotal=} {rate=}")          # temporary debug line
    return round(subtotal * (1 - rate), 2)


for amount in [80.00, 100.00, 150.00]:
    print(f"{amount:>7.2f} -> {final_price(amount):>7.2f}")
