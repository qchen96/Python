import json
from abc import ABC, abstractmethod

# Transaction belongs to the same banking package
from .transaction import Transaction


class BankAccount(ABC):
    # Abstract base class containing shared account functionality
    # Class attribute shared by all account subclasses
    accounts_opened = 0

    def __init__(self, owner, number, balance=0.0):
        # An account cannot start with a negative opening balance
        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self.owner = owner
        self.number = number

        # a protected attribute
        self._balance = balance

        # Composition: each account contains Transaction objects
        self.transactions = []

        # Count every successfully created account
        BankAccount.accounts_opened += 1

    @property
    def balance(self):
        # account balance is read only
        return self._balance

    @staticmethod
    def is_valid_amount(amount):
        # Accept positive integers and floats, but not booleans
        return type(amount) in (int, float) and amount > 0

    def deposit(self, amount):
        # Deposit money and record each transaction
        if not self.is_valid_amount(amount):
            raise ValueError("Deposit must be positive")

        self._balance += amount

        # Deposits are positive transactions
        self.transactions.append(Transaction("deposit", amount))

        return self._balance

    def withdraw(self, amount):
        # no negative savings balance
        if not self.is_valid_amount(amount):
            raise ValueError("Withdrawal must be positive")

        if amount > self._balance:
            raise ValueError("Insufficient funds")

        self._balance -= amount

        # Withdrawals are recorded as negative amounts
        self.transactions.append(Transaction("withdraw", -amount))

        return self._balance

    def transfer_to(self, other, amount):
        # Transfer money from this account to another account
        # If withdrawal fails, execution stops before the deposit
        self.withdraw(amount)
        other.deposit(amount)

        return self._balance

    def __str__(self):
        # readable account description
        if self._balance < 0:
            money = f"-${abs(self._balance):,.2f}"
        else:
            money = f"${self._balance:,.2f}"

        return f"Account {self.number} ({self.owner}): {money}"

    def __repr__(self):
        # Return a developer-friendly representation
        # type(self).__name__ uses the actual subclass name
        return (
            f"{type(self).__name__}("
            f"{self.owner!r}, {self.number!r}, {self._balance!r})"
        )

    @classmethod
    def from_string(cls, text):
        # Create an account from 'owner; number; balance'
        # Remove whitespace and convert the balance to a float
        owner, number, balance = [
            part.strip() for part in text.split(";")
        ]

        # cls ensures the correct subclass is created
        return cls(owner, number, float(balance))

    def statement(self):
        # Return the account summary followed by its transactions

        lines = [str(self)]

        for transaction in self.transactions:
            # Indent each transaction by four spaces
            lines.append(f"    {transaction}")

        return "\n".join(lines)

    def to_json(self):
        # Serialize basic account information as a JSON string

        return json.dumps({
            "type": type(self).__name__,
            "owner": self.owner,
            "number": self.number,
            "balance": round(self._balance, 2)
        })

    @abstractmethod
    def month_end(self):
        # Require every concrete subclass to implement month-end processing
        pass

class SavingsAccount(BankAccount):
    # Savings account that earns monthly interest

    def __init__(
        self, owner, number,
        balance=0.0, interest_rate=0.02
    ):
        # Initialize the attributes inherited from BankAccount
        super().__init__(owner, number, balance)

        self.interest_rate = interest_rate

    def month_end(self):
        # Calculate, add, and record monthly interest

        interest = round(
            self._balance * self.interest_rate, 2
        )

        # ignore zero or negative interest
        if interest <= 0:
            return 0.0

        self._balance += interest
        self.transactions.append(
            Transaction("interest", interest)
        )
        return interest


class CheckingAccount(BankAccount):
    # Checking account that allows limited overdrafts

    # Class attribute: the monthly overdraft fee
    MONTHLY_FEE = 15.0

    def __init__(
        self, owner, number,
        balance=0.0, overdraft_limit=100.0
    ):
        super().__init__(owner, number, balance)

        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        # Override withdrawal to allow a limited negative balance

        if not self.is_valid_amount(amount):
            raise ValueError("Withdrawal must be positive")

        # The balance cannot fall below the allowed overdraft limit.
        if self._balance - amount < -self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded")

        self._balance -= amount

        self.transactions.append(
            Transaction("withdraw", -amount)
        )

        return self._balance

    def month_end(self):
        # Charge a fee when the checking balance is negative

        if self._balance < 0:
            self._balance -= self.MONTHLY_FEE

            # Fees are negative transactions
            self.transactions.append(
                Transaction("fee", -self.MONTHLY_FEE)
            )
            return -self.MONTHLY_FEE
        return 0.0

def run_month_end(accounts):
    # Process month-end adjustments for a collection of accounts

    total = 0.0

    for account in accounts:
        # Polymorphism: Python selects the correct month_end() method
        total += account.month_end()
    return total