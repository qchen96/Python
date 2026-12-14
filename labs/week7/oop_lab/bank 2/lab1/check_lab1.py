"""check_lab1.py - Lab Stop 1 checker.

Put this file (and checklib.py) in the same folder as your account.py, then run:
    python check_lab1.py
"""
import sys

from checklib import check, equal, expect_error, load, summary

(BankAccount,) = load("account", "BankAccount")


def t_create():
    a = BankAccount("Ada", "1001", 250.0)
    equal((a.owner, a.number, a.balance), ("Ada", "1001", 250.0))
    equal(BankAccount("Bo", "1002").balance, 0.0)


def t_deposit():
    a = BankAccount("Ada", "1001", 250.0)
    equal(a.deposit(100), 350.0)
    equal(a.balance, 350.0)


def t_withdraw():
    a = BankAccount("Ada", "1001", 250.0)
    equal(a.withdraw(50), 200.0)
    equal(a.balance, 200.0)


def t_bad_amounts():
    a = BankAccount("Ada", "1001", 250.0)
    expect_error(ValueError, a.deposit, 0)
    expect_error(ValueError, a.deposit, -5)
    expect_error(ValueError, a.withdraw, -5)
    equal(a.balance, 250.0)


def t_overdraw():
    a = BankAccount("Ada", "1001", 250.0)
    expect_error(ValueError, a.withdraw, 1000)
    equal(a.balance, 250.0)


def t_negative_opening():
    expect_error(ValueError, BankAccount, "Ada", "1001", -1)


def t_read_only():
    a = BankAccount("Ada", "1001", 250.0)

    def set_it():
        a.balance = 1_000_000
    expect_error(AttributeError, set_it)


def t_str():
    equal(str(BankAccount("Ada", "1001", 250.0)), "Account 1001 (Ada): $250.00")
    equal(str(BankAccount("Bo", "1002", 1234.5)), "Account 1002 (Bo): $1,234.50")


def t_repr():
    equal(repr(BankAccount("Ada", "1001", 250.0)), "BankAccount('Ada', '1001', 250.0)")


def t_from_string():
    a = BankAccount.from_string("Ada; 1001; 250.00")
    equal(type(a), BankAccount)
    equal((a.owner, a.number, a.balance), ("Ada", "1001", 250.0))


def t_counter():
    before = BankAccount.accounts_opened
    BankAccount("X", "1"), BankAccount("Y", "2")
    equal(BankAccount.accounts_opened - before, 2)


def t_static():
    equal(BankAccount.is_valid_amount(5), True)
    equal(BankAccount.is_valid_amount(0.01), True)
    equal(BankAccount.is_valid_amount(0), False)
    equal(BankAccount.is_valid_amount("5"), False)


check("create an account; balance defaults to 0.0", t_create)
check("deposit() adds and returns the new balance", t_deposit)
check("withdraw() subtracts and returns the new balance", t_withdraw)
check("zero or negative amounts raise ValueError", t_bad_amounts)
check("withdrawing too much raises ValueError, balance unchanged", t_overdraw)
check("negative opening balance raises ValueError", t_negative_opening)
check("balance is a read-only property", t_read_only)
check("__str__ format", t_str)
check("__repr__ format", t_repr)
check("BankAccount.from_string() class method", t_from_string)
check("accounts_opened class attribute counts new accounts", t_counter)
check("BankAccount.is_valid_amount() static method", t_static)
sys.exit(summary("Lab Stop 1"))
