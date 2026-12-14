# Command-line interface for the banking package

import argparse
import sys

from banking import SavingsAccount, CheckingAccount

def main(argv=None):
    # Create an account and perform requested operations

    # Define the command-line arguments
    parser = argparse.ArgumentParser(
        description="Create and manage a bank account."
    )

    # Required positional arguments
    parser.add_argument("owner", help="Account owner's name")
    parser.add_argument("number", help="Account number")

    # Optional account type, restricted to two choices
    parser.add_argument(
        "--type",
        choices=["savings", "checking"],
        default="checking",
        help="Account type (default: checking)"
    )

    parser.add_argument(
        "--balance",
        type=float,
        default=0.0,
        help="Opening balance (default: 0)"
    )

    parser.add_argument(
        "--deposit",
        type=float,
        help="Amount to deposit"
    )

    parser.add_argument(
        "--withdraw",
        type=float,
        help="Amount to withdraw"
    )

    # store_true makes --month-end a flag with no value
    parser.add_argument(
        "--month-end",
        action="store_true",
        help="Apply the account's month-end rule"
    )

    args = parser.parse_args(argv)

    try:
        # Create the selected account subclass
        if args.type == "savings":
            account = SavingsAccount(
                args.owner,
                args.number,
                args.balance
            )
        else:
            account = CheckingAccount(
                args.owner,
                args.number,
                args.balance
            )

        # Apply operations in the required order
        # Use 'is not None' so zero is still validated
        if args.deposit is not None:
            account.deposit(args.deposit)

        if args.withdraw is not None:
            account.withdraw(args.withdraw)

        if args.month_end:
            account.month_end()

    except ValueError as error:
        # Send errors to stderr and do not print account details
        print(f"Error: {error}", file=sys.stderr)
        return 1

    # Only print after all operations succeed
    print(account)

    for transaction in account.transactions:
        print(f"    {transaction}")

    return 0


# Execute main() only when run as a script
if __name__ == "__main__":
    sys.exit(main())