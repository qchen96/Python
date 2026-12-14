# EXPLANATION.md — Budget Toolkit

**Name:** TODO
**Pace email:** TODO

Answer every question in your own words. Short, precise answers are best — a few
sentences each. Replace every `TODO`. Code you could not explain here earns no credit
(see the syllabus plagiarism policy).

## Q1. Mutate, or return something new?

For each function, write **MUTATES** or **NEW**, then one sentence on why that design fits.

| Function | MUTATES / NEW | Why this design? |
|---|---|---|
| `add_expense` | TODO | TODO |
| `add_many` | TODO | TODO |
| `without_category` | TODO | TODO |
| `apply_refund` | TODO | TODO |
| `largest` | TODO | TODO |
| `by_category` | TODO | TODO |

## Q2. Why does `apply_refund` copy the `tags` dict separately?

Run this experiment in your `budget_toolkit` folder and paste the output.
Then explain what it shows, and what would go wrong in `apply_refund` if you
only wrote `new_expense = dict(expense)`.

```python
from budget.records import make_expense
e = make_expense(10, "books", paid_with="card")
shallow = dict(e)
shallow["tags"]["refunded"] = 5
print(e["tags"])
```

Output: TODO

Explanation: TODO

## Q3. Predict the output — BEFORE running it

Write your prediction first, then run the code and record the real output.
Explain each of the four printed values.

```python
from budget.records import make_expense, add_expense


def tidy(ledger, limit):
    ledger = [e for e in ledger if e["amount"] < limit]
    limit = 0
    return len(ledger)


def tag_all(ledger, **tags):
    for e in ledger:
        e["tags"].update(tags)


book = []
add_expense(book, make_expense(5, "food"))
add_expense(book, make_expense(50, "fun"))
cap = 20
n = tidy(book, cap)
tag_all(book, term="fall")
print(n, len(book), cap, book[0]["tags"])
```

My prediction: TODO

Actual output: TODO

Explanation of each value: TODO

## Q4. Follow `currency="EUR "` through the code

`build_report(ledger, currency="EUR ")` is called. Trace where the argument
`currency="EUR "` travels and how it ends up in each line of the report.
Name the parameter that collects it and the call that passes it on.

TODO

## Q5. `python budget/report.py` vs. `python -m budget.report`

Explain why the first command fails with `ModuleNotFoundError: No module named 'budget'`
while the second one works, using what you know about where Python looks for modules.

TODO

## Q6. Tools and help used

List any help you used (classmates, tutors, websites, AI tools) and what for. If you
used an AI tool for any code, say which parts and confirm that you can explain them.
Writing "None" is fine if that is true.

TODO
