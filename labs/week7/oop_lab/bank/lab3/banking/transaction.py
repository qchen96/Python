# Represent one deposit, withdrawal, interest payment, or fee

from datetime import date

class Transaction:
    def __init__(self, kind, amount):
        if kind not in ("deposit", "withdraw", "interest", "fee"):
            raise ValueError("Invalid transaction kind")
        self.kind = kind
        self.amount = amount
        self.date = date.today()

    def __str__(self):
        return f"{self.kind:<10}{self.amount:+10.2f}"