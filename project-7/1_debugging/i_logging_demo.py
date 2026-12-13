"""
Part 1 - Example I: the logging module -- print debugging that you can
switch off without deleting lines.

Levels, from least to most serious: DEBUG < INFO < WARNING < ERROR < CRITICAL.
basicConfig(level=...) chooses the lowest level that is shown.
Change level=logging.DEBUG to level=logging.WARNING and re-run:
the DEBUG and INFO lines disappear, but the code stays the same.

Run:   python i_logging_demo.py
"""
import logging

logging.basicConfig(level=logging.DEBUG,
                    format="%(levelname)-8s %(funcName)s: %(message)s")


def restock(stock, item, amount):
    logging.debug("before: %s=%s, adding %s", item, stock.get(item), amount)
    if amount <= 0:
        logging.warning("ignored non-positive restock amount %s for %s", amount, item)
        return stock
    stock[item] = stock.get(item, 0) + amount
    logging.info("restocked %s -> %s", item, stock[item])
    return stock


inventory = {"Notebook": 10}
restock(inventory, "Notebook", 5)
restock(inventory, "Stapler", 0)
