"""
Part 4 - Example D: fixing data types and dirty text.

CSV files only contain text. pandas guesses each column's type; one bad
value (like "N/A" or "$24.99") turns a whole numeric column into text.
Run:   python d_dirty_text_and_types.py
"""
import pandas as pd

raw = pd.DataFrame({
    "product":  ["Mouse", "Cable", "Lamp", "Desk", "Chair"],
    "category": ["Electronics", " electronics", "HOME", "Home ", "home"],
    "price":    ["24.99", "$9.99", "18.50", "$1,249.00", ""],
    "quantity": ["3", "10", "N/A", "1", "2"],
    "date":     ["2026-01-04", "2026-01-05", "2026-02-10", "2026-02-13", "2026-03-02"],
})
print(raw.dtypes, "\n")

df = raw.copy()

# 1. Text clean-up with the .str accessor (applies a string method to every row)
df["category"] = df["category"].str.strip().str.title()

# 2. Remove "$" and "," and convert to numbers. errors="coerce" turns
#    anything that still is not a number (here: "") into NaN instead of crashing.
df["price"] = pd.to_numeric(
    df["price"].str.replace("$", "", regex=False).str.replace(",", "", regex=False),
    errors="coerce")
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")

# 3. Real dates let you sort by time and pull out months, weekdays, ...
df["date"] = pd.to_datetime(df["date"])
df["month"] = df["date"].dt.to_period("M").astype(str)

print(df)
print()
print(df.dtypes)
print("\ncategories now:", sorted(df["category"].unique()))
