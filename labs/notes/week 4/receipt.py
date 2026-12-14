"""Lab 2 solution - Variables, numbers, and strings (Ch. 2)

A receipt printer. No functions yet - straight-line script.
"""
# Task 1: messy input, like you'd get from a user or a file
raw_name = "   ada LOVELACE  "
customer = raw_name.strip().title()          # Java: raw.trim() ... no built-in title case
print(f"Customer: {customer}")

# Task 2: numbers - no declared types; the VALUE has the type
item = "Python Crash Course"
price = 39.95        # float  (Java double)
qty = 3              # int    (Java int, but arbitrary precision!)
tax_rate = 0.08875   # NYC sales tax

subtotal = price * qty
tax = subtotal * tax_rate
total = subtotal + tax

# Task 3: f-string formatting (Java: String.format("%-20s %8.2f", ...))
print(f"{item:<22}{qty:>3} x ${price:>6.2f}")
print(f"{'Subtotal':<22}{'':>3}   ${subtotal:>7.2f}")
print(f"{'Tax':<22}{'':>3}   ${tax:>7.2f}")
print(f"{'TOTAL':<22}{'':>3}   ${total:>7.2f}")

# Task 4: division - the #1 Java-to-Python surprise
print(7 / 2, 7 // 2, 7 % 2, -7 // 2)        # 3.5 3 1 -4   (// floors, Java truncates to -3)

# Task 5: ints never overflow (Java long wraps at 2**63 - 1)
print(2 ** 100)

# Task 6: strings are immutable - methods RETURN new strings
tag = "cs661"
tag.upper()                 # result thrown away!
print(tag)                  # still 'cs661'
tag = tag.upper()           # rebind the name to the new string
print(tag)                  # 'CS661'

# Task 7: str + int is an error in Python (Java would auto-convert)
# print("Qty: " + qty)      # TypeError: can only concatenate str (not "int") to str
print("Qty: " + str(qty))   # explicit conversion
print(f"Qty: {qty}")        # or just use an f-string
