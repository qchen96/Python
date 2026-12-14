# Generate a report using the banking package

from banking import SavingsAccount, CheckingAccount, run_month_end


def main():
    # Create sample accounts and print their month-end reports

    savings = SavingsAccount("Ada", "2001", 1000.0)
    checking = CheckingAccount("Bo", "3001", 50.0)

    savings.deposit(100.0)
    checking.withdraw(120.0)

    accounts = [savings, checking]

    total = run_month_end(accounts)

    print("Month-end total:", total)

    for account in accounts:
        print(account)
        print(account.to_json())
        print()


# Importing this module does not execute main()
if __name__ == "__main__":
    main()