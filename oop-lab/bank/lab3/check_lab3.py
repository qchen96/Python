"""check_lab3.py - Lab Stop 3 checker.

Put this file (and checklib.py) in your lab3 folder - the one that CONTAINS the
banking/ folder and bank_report.py - then run:
    python check_lab3.py
"""
import importlib
import json
import os
import subprocess
import sys
from datetime import date

from checklib import check, equal, summary

HERE = os.path.dirname(os.path.abspath(__file__))
try:
    banking = importlib.import_module("banking")
except Exception as e:
    print(f"FAIL  could not import the banking package\n        -> {type(e).__name__}: {e}")
    print("Run this checker from the folder that contains banking/ and bank_report.py.")
    sys.exit(1)


def t_is_package():
    equal(os.path.isfile(os.path.join(HERE, "banking", "__init__.py")), True)


def t_modules():
    accounts = importlib.import_module("banking.accounts")
    transaction = importlib.import_module("banking.transaction")
    for name in ("BankAccount", "SavingsAccount", "CheckingAccount"):
        if not hasattr(accounts, name):
            raise AssertionError(f"banking/accounts.py has no {name}")
    if not hasattr(transaction, "Transaction"):
        raise AssertionError("banking/transaction.py has no Transaction")


def t_reexport():
    from banking import BankAccount, CheckingAccount, SavingsAccount, Transaction  # noqa: F401


def t_all():
    equal(sorted(banking.__all__), sorted(["BankAccount", "SavingsAccount", "CheckingAccount", "Transaction", "run_month_end"]))


def t_relative_import():
    src = open(os.path.join(HERE, "banking", "accounts.py")).read()
    if "from .transaction import" not in src:
        raise AssertionError("accounts.py should use a relative import: from .transaction import Transaction")


def t_date():
    from banking import SavingsAccount
    s = SavingsAccount("Ada", "2001", 10.0)
    s.deposit(5)
    equal(isinstance(s.transactions[0].date, date), True)


def t_json():
    from banking import CheckingAccount
    data = json.loads(CheckingAccount("Bo", "3001", 50.5).to_json())
    equal(data, {"type": "CheckingAccount", "owner": "Bo", "number": "3001", "balance": 50.5})


def t_no_star():
    for root, _, files in os.walk(HERE):
        for f in files:
            if f.endswith(".py") and f not in ("check_lab3.py", "check_lab4.py", "checklib.py"):
                if "import *" in open(os.path.join(root, f)).read():
                    raise AssertionError(f"{f} uses 'import *'")


def t_report_runs():
    r = subprocess.run([sys.executable, "bank_report.py"], cwd=HERE, capture_output=True, text=True, timeout=30)
    if r.returncode != 0:
        raise AssertionError("bank_report.py crashed:\n" + r.stderr.strip()[-400:])
    if "CheckingAccount" not in r.stdout:
        raise AssertionError("bank_report.py should print each account's to_json()")


check("banking/ is a package (has __init__.py)", t_is_package)
check("classes live in banking/accounts.py and banking/transaction.py", t_modules)
check("from banking import ... works (re-exported in __init__.py)", t_reexport)
check("banking.__all__ lists the public names", t_all)
check("accounts.py imports Transaction with a relative import", t_relative_import)
check("each Transaction has a datetime.date", t_date)
check("to_json() returns the account as JSON", t_json)
check("no 'import *' anywhere", t_no_star)
check("bank_report.py runs and prints the accounts", t_report_runs)
sys.exit(summary("Lab Stop 3"))
