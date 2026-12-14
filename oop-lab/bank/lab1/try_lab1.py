from account import BankAccount
a = BankAccount("Ada", "1001", 250.0)
a.deposit(100)
a.withdraw(30)
print(a)
print(repr(a))
print(a.balance)
try:
    a.withdraw(1000)
except ValueError as e:
    print("Error:", e)
b = BankAccount.from_string("Bo; 1002; 1234.5")
print(b)
print("Accounts opened:", BankAccount.accounts_opened)
print(BankAccount.is_valid_amount(-5))