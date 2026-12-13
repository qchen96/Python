"""
Exercise 1 (debugging): this receipt printer has THREE bugs:
  - one SYNTAX error   (the program will not even start)
  - one RUNTIME error  (it crashes with a traceback)
  - one LOGIC error    (it runs, but the total is wrong)

Fix them one at a time. For each, write a one-line comment saying
which kind of error it was and how you found it.

Expected final output:
    Notebook   x 4  $  13.00
    Stapler    x 2  $   9.00
    Desk Lamp  x 1  $  18.50
    TOTAL           $  40.50
"""

cart = [
    {"name": "Notebook", "price": 3.25, "qty": 4},
    {"name": "Stapler", "price": 4.50, "qty": 2},
    {"name": "Desk Lamp", "price": 18.50, "qty": "1"},
]

def line_total(item):
    return item["price"] * float(item["qty"])

total = 0
for item in cart:
    amount = line_total(item)
    print(f"{item['name']:<10} x {item['qty']}  ${amount:>7.2f}")
    total += amount
print(f"{'TOTAL':<15} ${total:>7.2f}")
