# EXPLANATION.md — Budget Toolkit

**Name:** Qian Chen
**Pace email:** qc29674n@pace.edu or qchen@pace.edu

Answer every question in your own words. Short, precise answers are best — a few
sentences each. Replace every `TODO`. Code you could not explain here earns no credit
(see the syllabus plagiarism policy).

## Q1. Mutate, or return something new?

For each function, write **MUTATES** or **NEW**, then one sentence on why that design fits.

| Function | MUTATES / NEW | Why this design? |
|---|---|---|
| `add_expense` | MUTATES | ledger.append(expense) adds expense to ledger |
| `add_many` | MUTATES | it calls add_expense which appends expense to ledger |
| `without_category` | NEW |  |new_ledger is created and returned|
| `apply_refund` | NEW | a new dictionary is created and returned |
| `largest` | NEW | returns a new list |
| `by_category` | NEW | returns a new dictionary |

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

Output: {'paid_with': 'card', 'refunded': 5}

Explanation: a dictionary object is mutable. We don't want to change the original expense, use copy() to make a new dictionary object for the change. The above code shows that the original expense e has been changed. It will cause problems when other functions call for original expense.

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
===
My prediction: 2  2  20  "fall"

Actual output: 1  2  20   {"term":"fall"}

Explanation of each value: the first value 1 is counting the expense less than 20, so only the first expense 5 < 20 , the second expense is 50 > 20; the second value 2 is counting number of expenses in the ledger;the third value 20 is cap value, integer, mutates; last one is a pair of dictionary: {key:value}

## Q4. Follow `currency="EUR "` through the code

`build_report(ledger, currency="EUR ")` is called. Trace where the argument
`currency="EUR "` travels and how it ends up in each line of the report.
Name the parameter that collects it and the call that passes it on.
===
1) 'currency = 'EUR ' travels through **line_options which collects it as a dictionary: {"currency": "EUR "}.
2) Inside build_report function, format_line(category, amount,**line_options) turns back the dictionary to key word arguments. 
3) In format_line(label, amount, *, width=24, currency="$"), default value "$" was overrided by "EUR ". 
4) Function format_line returns f"{label:<{width}}{currency}{amount:>9,.2f}",the {currency} placeholder inserts "EUR " between the padded label and the right-aligned amount.
5) every format_line call in build_report (category lines, over-budget lines and the TOTAL line), so the whole report uses the same currency 'EUR '.

## Q5. `python budget/report.py` vs. `python -m budget.report`

Explain why the first command fails with `ModuleNotFoundError: No module named 'budget'`
===
 Typing 'python budget/report.py' same as clicking ▶ Run in VS Code, report.py was run as a file path. It fails because Python searches for imports starting from the folder that file is in, which is budget/. From inside budget/, there's no folder called budget, so from budget.stats import ..., fails.

'python -m budget.report' works since Python looks for modules. It searches from the current folder, budget_toolkit/, where it can see the budget folder.

## Q6. Tools and help used

List any help you used (classmates, tutors, websites, AI tools) and what for. If you
used an AI tool for any code, say which parts and confirm that you can explain them.
Writing "None" is fine if that is true.

=== I used Claud as a tutor. I tried to use Codex but it doesn't work yet and I will spend time to figure it out. 