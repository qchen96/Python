"""check_lab2.py - Lab Stop 2 checker.

Put this file (and checklib.py) in the same folder as your account.py, then run:
    python check_lab2.py
"""
import inspect
import sys

from checklib import check, equal, expect_error, load, summary

BankAccount, SavingsAccount, CheckingAccount, Transaction, run_month_end = load(
    "account", "BankAccount", "SavingsAccount", "CheckingAccount", "Transaction", "run_month_end")


def t_abstract():
    expect_error(TypeError, BankAccount, "Ada", "1001")


def t_hierarchy():
    equal(issubclass(SavingsAccount, BankAccount), True)
    equal(issubclass(CheckingAccount, BankAccount), True)


def t_super_init():
    s = SavingsAccount("Ada", "2001", 1000.0)
    equal((s.owner, s.number, s.balance, s.interest_rate), ("Ada", "2001", 1000.0, 0.02))
    c = CheckingAccount("Bo", "3001", 50.0)
    equal((c.owner, c.balance, c.overdraft_limit), ("Bo", 50.0, 100.0))


def t_inherited():
    s = SavingsAccount("Ada", "2001", 100.0)
    s.deposit(50)
    expect_error(ValueError, s.withdraw, 500)
    equal(s.balance, 150.0)
    equal(str(s), "Account 2001 (Ada): $150.00")


def t_interest():
    s = SavingsAccount("Ada", "2001", 1000.0, 0.02)
    equal(s.month_end(), 20.0)
    equal(s.balance, 1020.0)


def t_overdraft():
    c = CheckingAccount("Bo", "3001", 50.0)
    equal(c.withdraw(120), -70.0)
    expect_error(ValueError, c.withdraw, 40)
    equal(c.balance, -70.0)
    equal(str(c), "Account 3001 (Bo): -$70.00")


def t_fee():
    c = CheckingAccount("Bo", "3001", 50.0)
    c.withdraw(120)
    equal(c.month_end(), -15.0)
    equal(c.balance, -85.0)
    equal(CheckingAccount("Cy", "3002", 10.0).month_end(), 0.0)


def t_override_only():
    equal("withdraw" in vars(CheckingAccount), True)
    equal("withdraw" in vars(SavingsAccount), False)


def t_transactions():
    c = CheckingAccount("Bo", "3001", 50.0)
    c.deposit(100)
    c.withdraw(30)
    kinds = [(t.kind, t.amount) for t in c.transactions]
    equal(kinds, [("deposit", 100), ("withdraw", -30)])
    equal(all(isinstance(t, Transaction) for t in c.transactions), True)


def t_transaction_str():
    equal(str(Transaction("deposit", 100.0)), "deposit      +100.00")
    equal(str(Transaction("fee", -15.0)), "fee           -15.00")


def t_month_end_recorded():
    s = SavingsAccount("Ada", "2001", 1000.0)
    s.month_end()
    equal((s.transactions[-1].kind, s.transactions[-1].amount), ("interest", 20.0))


def t_polymorphism():
    c = CheckingAccount("Bo", "3001", 50.0)
    c.withdraw(120)
    equal(run_month_end([SavingsAccount("Ada", "2001", 1000.0), c]), 5.0)
    src = inspect.getsource(run_month_end)
    if "isinstance" in src or "type(" in src:
        raise AssertionError("run_month_end should not check types; let each account decide")


def t_repr_subclass():
    equal(repr(SavingsAccount("Ada", "2001", 10.0)), "SavingsAccount('Ada', '2001', 10.0)")


def t_from_string_subclass():
    s = SavingsAccount.from_string("Ada;2001;100")
    equal((type(s), s.balance, s.interest_rate), (SavingsAccount, 100.0, 0.02))


check("BankAccount is abstract (cannot be created)", t_abstract)
check("SavingsAccount and CheckingAccount inherit from BankAccount", t_hierarchy)
check("subclasses call super().__init__ and add their own attribute", t_super_init)
check("subclasses inherit deposit, withdraw and __str__", t_inherited)
check("SavingsAccount.month_end() adds interest", t_interest)
check("CheckingAccount.withdraw() allows overdraft; __str__ shows -$", t_overdraft)
check("CheckingAccount.month_end() charges $15 when negative", t_fee)
check("only CheckingAccount overrides withdraw()", t_override_only)
check("deposits and withdrawals are recorded as Transaction objects", t_transactions)
check("Transaction __str__ format", t_transaction_str)
check("month_end() changes are recorded too", t_month_end_recorded)
check("run_month_end() works polymorphically, without type checks", t_polymorphism)
check("__repr__ shows the real class name", t_repr_subclass)
check("SavingsAccount.from_string() returns a SavingsAccount", t_from_string_subclass)
sys.exit(summary("Lab Stop 2"))
