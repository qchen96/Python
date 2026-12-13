"""
Guided build - the finished, tested sales-analysis module.

Every function takes data IN and returns a result OUT (no printing,
no hidden global state), which is what makes each one easy to test in
test_sales_analysis.py. Only main() reads the file and prints.

Cleaning rules (each one is a decision you should be able to defend):
  1. Drop exact duplicate rows (the same order recorded twice).
  2. unit_price: strip "$" and "," and convert to a number.
  3. category: strip spaces and use Title Case ("electronics " -> "Electronics").
  4. region: missing -> "Unknown" (keep the sale; region is not needed for revenue).
  5. unit_price missing -> fill with that PRODUCT's median price
     (the same product has a known catalogue price, so this is a safe guess).
  6. quantity missing, non-numeric, zero or negative -> drop the row
     (we cannot guess how many items were sold).
  7. Add revenue = unit_price * quantity, and a month column.

Run (from this folder):   python sales_analysis.py
Test (from this folder):  python -m pytest -v
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")            # draw into files; no window needed
import matplotlib.pyplot as plt
import pandas as pd

NAVY, CYAN = "#1F4E79", "#00A3E0"


# ---------------------------------------------------------------- cleaning
def clean_price(value):
    """'$1,249.00' -> 1249.0, ' 24.99 ' -> 24.99, '' / None / 'N/A' -> NaN."""
    if pd.isna(value):
        return float("nan")
    text = str(value).strip().replace("$", "").replace(",", "")
    try:
        return float(text)
    except ValueError:
        return float("nan")


def normalize_category(text):
    """' electronics ' -> 'Electronics'; missing stays missing."""
    if pd.isna(text):
        return text
    return str(text).strip().title()


def quality_report(df):
    """Return a dict describing data problems, WITHOUT changing df."""
    qty = pd.to_numeric(df["quantity"], errors="coerce")
    return {
        "rows": len(df),
        "duplicate_rows": int(df.duplicated().sum()),
        "missing": {col: int(n) for col, n in df.isna().sum().items() if n > 0},
        "bad_quantity": int((qty.isna() | (qty <= 0)).sum()),
    }


def clean_sales(raw):
    """Apply cleaning rules 1-7 to a raw sales DataFrame; return a NEW DataFrame."""
    df = raw.drop_duplicates().copy()                                     # rule 1
    df["unit_price"] = df["unit_price"].apply(clean_price)                # rule 2
    df["category"] = df["category"].apply(normalize_category)             # rule 3
    df["region"] = df["region"].fillna("Unknown")                         # rule 4
    product_median = df.groupby("product")["unit_price"].transform("median")
    df["unit_price"] = df["unit_price"].fillna(product_median)            # rule 5
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")       # rule 6
    df = df[df["quantity"] > 0].copy()          # NaN > 0 is False, so NaN rows go too
    df["quantity"] = df["quantity"].astype(int)
    df["order_date"] = pd.to_datetime(df["order_date"])                   # rule 7
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    df["revenue"] = (df["unit_price"] * df["quantity"]).round(2)
    return df.reset_index(drop=True)


def price_outliers(df, tolerance=0.5):
    """Rows whose unit_price differs from the product's median by more than
    `tolerance` (0.5 = 50%). Returned for a human to review -- not deleted."""
    median = df.groupby("product")["unit_price"].transform("median")
    off_by = (df["unit_price"] - median).abs() / median
    return df[off_by > tolerance]


# ---------------------------------------------------------------- analysis
def revenue_by(df, column):
    """Total revenue per value of `column`, highest first."""
    return df.groupby(column)["revenue"].sum().round(2).sort_values(ascending=False)


def monthly_revenue(df):
    """Total revenue per month, in calendar order."""
    return df.groupby("month")["revenue"].sum().round(2).sort_index()


def top_products(df, n=3):
    """The n products with the highest total revenue."""
    return revenue_by(df, "product").head(n)


def summary(df):
    """A few headline numbers as a dict."""
    return {
        "orders": len(df),
        "units": int(df["quantity"].sum()),
        "revenue": round(float(df["revenue"].sum()), 2),
        "average_order_value": round(float(df["revenue"].mean()), 2),
    }


# ---------------------------------------------------------------- charts
def plot_bar(series, title, ylabel, path):
    """Bar chart of a Series (index -> bar labels) saved to path."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.bar(series.index.astype(str), series.values, color=NAVY)
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)
    return path


def plot_monthly(series, path):
    """Line chart of monthly revenue saved to path."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.plot(series.index, series.values, marker="o", color=CYAN, linewidth=2)
    ax.set_title("Monthly Revenue")
    ax.set_ylabel("Revenue ($)")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)
    return path


# ---------------------------------------------------------------- main
def main():
    raw = pd.read_csv(Path(__file__).with_name("sales_data_messy.csv"))
    print("Data quality BEFORE cleaning:", quality_report(raw))

    df = clean_sales(raw)
    print(f"Rows: {len(raw)} raw -> {len(df)} clean")

    outliers = price_outliers(df)
    if not outliers.empty:
        print("\nPlease review these suspicious prices:")
        print(outliers[["order_id", "product", "unit_price", "quantity"]].to_string(index=False))

    print("\nSummary:", summary(df))
    print("\nRevenue by category:\n", revenue_by(df, "category").to_string(), sep="")
    print("\nRevenue by region:\n", revenue_by(df, "region").to_string(), sep="")
    print("\nMonthly revenue:\n", monthly_revenue(df).to_string(), sep="")
    print("\nTop 3 products:\n", top_products(df).to_string(), sep="")

    plot_bar(revenue_by(df, "category"), "Revenue by Category", "Revenue ($)",
             "revenue_by_category.png")
    plot_bar(revenue_by(df, "region"), "Revenue by Region", "Revenue ($)",
             "revenue_by_region.png")
    plot_monthly(monthly_revenue(df), "monthly_revenue.png")
    print("\nSaved: revenue_by_category.png, revenue_by_region.png, monthly_revenue.png")


if __name__ == "__main__":
    main()
