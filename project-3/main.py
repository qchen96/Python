# This demo builds an Inventory of four items (one PerishableItem), deliberately triggers
# OutOfStockError and ItemNotFoundError and catches both with try/except so no traceback
# reaches the user, saves the inventory to inventory.json, reloads it into a brand-new
# Inventory object, and prints the reloaded contents and total value to prove that
# persistence (including the PerishableItem subclass and its expiration date) works.

from item import Item, PerishableItem
from inventory import Inventory
from inventory_errors import InventoryError
import tabulate as tb

inventory = Inventory()
inventory.add_item(Item("Stainless Steel Spoon", 10.99, 100))
inventory.add_item(Item("Stainless Steel Fork", 11.99, 90))
inventory.add_item(Item("Waterproof Apron", 8.99, 50))
inventory.add_item(PerishableItem("Cheese Cake", 21.99, 10, "2026-10-01"))

def inventory_table(inv):
    rows = [
        (item.name, item.quantity, f"${item.price:.2f}",
         f"${item.total_value():.2f}", getattr(item, "expiration_date", "-"))
        for item in inv.items.values()
    ]
    rows.append(("TOTAL", "", "", f"${inv.total_value():.2f}", ""))
    return tb.tabulate(
        rows,
        headers=["Item", "Quantity", "Price", "Value", "Expires"],
        tablefmt="fancy_grid"
    )

print("Original inventory:")
print(inventory_table(inventory))
print()

for name, qty in [("Cheese Cake", 50), ("Golden Plate", 1)]:
    try:
        inventory.remove_stock(name, qty)
    except InventoryError as e:
        print(f"Error: {e}")

inventory.save_to_file("inventory.json")
reloaded = Inventory.load_from_file("inventory.json")

print("\nReloaded inventory:")
print(inventory_table(reloaded))
