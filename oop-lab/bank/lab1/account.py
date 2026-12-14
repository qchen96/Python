class BankAccount:
    # class attribute, shared by all objects
    accounts_opened = 0
    # constructor
    def __init__(self, owner, number, balance=0.0):
        self.owner = owner
        self.number = number
        if balance < 0.0:
            raise ValueError("Balance cannot be negative.")
        else:
            self._balance = balance # protected attribute,only for read
    # count number of accounts opened at 0
        BankAccount.accounts_opened += 1

    # deposit method 
    def deposit(self,amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self._balance += amount
        return self._balance
    # withdraw method
    def withdraw(self,amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        return self._balance
    
    # properties for class attributes
    @property #getter
    def balance(self):
        return self._balance
    # set up for printing objects
    def __str__(self):
        return f"Account {self.number} ({self.owner}): ${self._balance:,.2f}"
    def __repr__(self):
        return (f"BankAccount('{self.owner}', "
                f"'{self.number}', {self._balance:,.1f})")
    # builds an acount from the input text,remove spaces, balance is a float
    # class method, alternative constructor
    @classmethod # class level
    def from_string(cls,text):
        owner, number, balance = [x.strip() for x in text.split(";")]
        return cls(owner, number, float(balance))

    # static method, class level, not oop, shared by all ojects
    @staticmethod 
    def is_valid_amount(amount):
        return isinstance(amount,(int,float)) and amount > 0

    def transfer_to(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        return self._balance