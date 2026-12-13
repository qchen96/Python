#%% Item class with __init__, __str__, __eq__, total_value(), to_dict(), and from_dict() (classmethod)

class Item:
    def __init__ (self,name,price,quantity):
        self.name = name 
        self.price = price 
        self.quantity = quantity

    def __str__(self):
        return f"{self.name}: {self.quantity} @ ${self.price:.2f}"

    def __eq__(self,other):
        return self.name == other.name and self.price == other.price

    def total_value(self):
        return float(self.price) * int(self.quantity)

    def to_dict(self):
        return {"type": "Item", "name":self.name, 
                "price": self.price,
                "quantity":self.quantity}

    @classmethod
    def from_dict(cls,data):
        return cls(data["name"],data["price"],data["quantity"])

class PerishableItem(Item):
    def __init__(self,name,price,quantity,expiration_date):
        super().__init__(name,price,quantity)
        self.expiration_date = expiration_date

    def __str__(self):
        return f"{super().__str__()} (expires {self.expiration_date})"

    def to_dict(self):
        data = super().to_dict()
        data["type"] = "PerishableItem"
        data["expiration_date"] = self.expiration_date
        return data

    @classmethod
    def from_dict(cls,data):
        return cls(data["name"],data["price"],data["quantity"],data["expiration_date"])

# %%
