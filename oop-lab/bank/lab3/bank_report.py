# Demonstrate the banking package and generate account reports
# Import from the package rather than its individual modules

from banking import SavingsAccount, CheckingAccount, run_month_end

def main():
    # Create one account of each concrete subclass
    savings = SavingsAccount("Ada", "2001", 1000.0)
    checking = CheckingAccount("Bo", "3001", 50.0)

    # Perform transactions before month-end processing
    savings.deposit(100.0)
    checking.withdraw(120.0)

    accounts = [savings, checking]

    # Each account calculates its own interest or fee
    total = run_month_end(accounts)

    print(f"Total month-end adjustment: ${total:+.2f}")

    for account in accounts:
        # Print the readable account description
        print(account)

        # Print the account information as JSON
        print(account.to_json())
        print()

# Run main() only when this file is executed directly
if __name__ == "__main__":
    main()