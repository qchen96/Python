#%% at least two custom exceptions — 
# ItemNotFoundError and OutOfStockError — 
# both inheriting from a common InventoryError base class.

class InventoryError(Exception):
    pass

class OutOfStockError(InventoryError):
    def __init__(self,name,requested,available):
        super().__init__(f"Cannot remove {requested} of '{name}': only {available} in stock")

class ItemNotFoundError(InventoryError):
    def __init__(self,name,requested):
        super().__init__(f"Cannot remove {requested} of '{name}': item not found")
# %%
