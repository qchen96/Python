#%% Inventory class with add_item(), remove_stock() (raising the appropriate custom exception),
# list_items(), total_value(), save_to_file(path), and load_from_file(path) (classmethod).

import json
from inventory_errors import ItemNotFoundError, OutOfStockError
from item import Item, PerishableItem

ITEM_TYPES = {"Item": Item, "PerishableItem": PerishableItem}

class Inventory:
    def __init__(self):
        self.items = {}

    def add_item(self,item):
        self.items[item.name] = item

    def remove_stock(self,name,quantity):
        if name not in self.items:
            raise ItemNotFoundError(name,quantity)
        item = self.items[name]
        if quantity > item.quantity:
            raise OutOfStockError(name,quantity,item.quantity)
        item.quantity -= quantity

    def list_items(self):
        return [str(item) for item in self.items.values()]

    def total_value(self):
        return sum(item.total_value() for item in self.items.values())

    def save_to_file(self,path):
        data = [item.to_dict() for item in self.items.values()]
        with open(path,"w") as f:
            json.dump(data,f,indent = 2)

    @classmethod
    def load_from_file(cls,path):
        inventory = cls()
        with open(path) as f:
            for entry in json.load(f):
                item_class = ITEM_TYPES[entry.get("type","Item")]
                inventory.add_item(item_class.from_dict(entry))
        return inventory

# %%
