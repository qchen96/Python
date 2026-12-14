from abc import ABC, abstractmethod
# add class Transaction
class Transaction:
    def __init__(self, kind, amount):
        if kind not in ("deposit", "withdraw", "interest", "fee"):
            raise ValueError("Invalid transaction kind")

        self.kind = kind
        self.amount = amount

    def __str__(self):
        return f"{self.kind:<10}{self.amount:+10.2f}"

# from lab1/account.py 
class BankAccount(ABC):
    accounts_opened = 0
    
    def __init__(self, owner, number, balance=0.0):
        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self.owner = owner
        self.number = number
        self._balance = balance
        self.transactions = []

        BankAccount.accounts_opened += 1

    @property
    def balance(self):
        return self._balance

    @staticmethod
    def is_valid_amount(amount):
        return type(amount) in (int, float) and amount > 0

    def deposit(self, amount):
        if not self.is_valid_amount(amount):
            raise ValueError("Deposit must be positive")

        self._balance += amount
        self.transactions.append(Transaction("deposit", amount))

        return self._balance

    def withdraw(self, amount):
        if not self.is_valid_amount(amount):
            raise ValueError("Withdrawal must be positive")

        if amount > self._balance:
            raise ValueError("Insufficient funds")

        self._balance -= amount
        self.transactions.append(Transaction("withdraw", -amount))

        return self._balance
# new for lab2
    def transfer_to(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        return self._balance

    def __str__(self):
        if self._balance < 0:
            money = f"-${abs(self._balance):,.2f}"

        else:
            money = f"${self._balance:,.2f}"

        return f"Account {self.number} ({self.owner}): {money}"

    def __repr__(self):
        return (
            f"{type(self).__name__}("
            f"{self.owner!r}, {self.number!r}, "
            f"{self._balance!r})"
        )

    @classmethod
    def from_string(cls, text):
        owner, number, balance = [
            part.strip() for part in text.split(";")
        ]
        return cls(owner, number, float(balance))

    @abstractmethod
    def month_end(self):
        pass

# Inheritance 
class SavingsAccount(BankAccount):
    def __init__(
        self, owner, number,
        balance=0.0, interest_rate=0.02
    ):
        super().__init__(owner, number, balance)
        self.interest_rate = interest_rate

    def month_end(self):
        interest = round(self._balance * self.interest_rate, 2)

        if interest <= 0:
            return 0.0

        self._balance += interest
        self.transactions.append(Transaction("interest", interest))

        return interest

# also a child class 
class CheckingAccount(BankAccount):
    MONTHLY_FEE = 15.0

    def __init__(
        self, owner, number,
        balance=0.0, overdraft_limit=100.0
    ):
        super().__init__(owner, number, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if not self.is_valid_amount(amount):
            raise ValueError("Withdrawal must be positive")

        if self._balance - amount < -self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded")

        self._balance -= amount
        self.transactions.append(Transaction("withdraw", -amount))

        return self._balance

    def month_end(self):
        if self._balance < 0:
            self._balance -= self.MONTHLY_FEE
            self.transactions.append(
                Transaction("fee", -self.MONTHLY_FEE)
            )
            return -self.MONTHLY_FEE

        return 0.0

# a regular function, not a method of any class
def run_month_end(accounts):
    total = 0.0
    for account in accounts:
        total += account.month_end()
    return total

# add statement()
def statement(self):
    lines = [str(self)]

    for transaction in self.transactions:
        lines.append(f"    {transaction}")

    return "\n".join(lines)