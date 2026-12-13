"""
Part 4 - Example A: Series and DataFrame from scratch (no file needed).
Run:   python a_series_dataframe.py
"""
import pandas as pd

print("--- Series: a labelled 1-D array ---")
stock = pd.Series([10, 0, 25], index=["Notebook", "Stapler", "Pen"], name="stock")
print(stock)
print("stock['Pen'] =", stock["Pen"])
print("restock +5:\n", stock + 5, sep="")
print("out of stock:", list(stock[stock == 0].index))

print("\n--- DataFrame: a table of Series sharing one index ---")
df = pd.DataFrame({
    "product":  ["Notebook", "Stapler", "Pen", "Desk Lamp"],
    "category": ["Office", "Office", "Office", "Home"],
    "price":    [3.25, 4.50, 1.20, 18.50],
    "quantity": [40, 6, 100, 2],
})
print(df)
print("\nshape:", df.shape)               # (rows, columns)
print("columns:", list(df.columns))
print("index:", list(df.index))
print("\ndtypes:\n", df.dtypes, sep="")

print("\n--- Adding a computed column (vectorized) ---")
df["revenue"] = df["price"] * df["quantity"]
print(df)
