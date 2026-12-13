"""
Guided build - Stage 1: look before you clean.

Load the raw file WITHOUT changing anything and answer:
  How many rows? Which columns have the wrong type? What is missing?
  Are there duplicates? Any values that look impossible?
Run (from this folder):   python stage1_explore.py
"""
from pathlib import Path

import pandas as pd

pd.set_option("display.max_columns", None)   # show every column...
pd.set_option("display.width", 120)          # ...on one wide line

raw = pd.read_csv(Path(__file__).with_name("sales_data_messy.csv"))

print(f"Rows: {len(raw)}   Columns: {raw.shape[1]}")
print("\n--- dtypes (what pandas guessed) ---")
print(raw.dtypes)

print("\n--- missing values per column ---")
print(raw.isna().sum())

print("\n--- exact duplicate rows ---")
print(raw[raw.duplicated(keep=False)])

print("\n--- category spellings ---")
print(raw["category"].value_counts())

print("\n--- unit_price values that are not plain numbers ---")
as_number = pd.to_numeric(raw["unit_price"], errors="coerce")
print(raw.loc[as_number.isna(), ["order_id", "product", "unit_price"]])

print("\n--- quantity values that are not plain numbers, or not positive ---")
qty = pd.to_numeric(raw["quantity"], errors="coerce")
print(raw.loc[qty.isna() | (qty <= 0), ["order_id", "product", "quantity"]])
