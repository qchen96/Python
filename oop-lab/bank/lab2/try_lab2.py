# 14 checks
from account import CheckingAccount, SavingsAccount, run_month_end
ada = SavingsAccount("Ada", "2001", 1000.0)
bo = CheckingAccount("Bo", "3001", 50.0)
bo.deposit(25)
bo.withdraw(120)
print(ada)
print(bo)
print("Month-end total:", run_month_end([ada, bo]))
for account in (ada, bo):
    print(repr(account))
    for t in account.transactions:
        print(" ", t)
