"""
Part 4 - Example E: groupby -- split, apply, combine.
Run (from this folder):   python e_groupby.py
"""
from pathlib import Path

import pandas as pd

df = pd.read_csv(Path(__file__).with_name("gradebook.csv")).drop_duplicates()
df["average"] = df[["exam1", "exam2", "project"]].mean(axis=1).round(1)   # mean skips NaN

print("--- one statistic per group ---")
print(df.groupby("major")["average"].mean().round(1))

print("\n--- several statistics at once with agg() ---")
summary = df.groupby("major")["average"].agg(["count", "mean", "min", "max"]).round(1)
print(summary)

print("\n--- named aggregations, sorted ---")
report = (df.groupby("major")
            .agg(students=("student", "count"),
                 best_exam1=("exam1", "max"),
                 avg_attendance=("attendance", "mean"))
            .sort_values("best_exam1", ascending=False)
            .round(2))
print(report)

print("\n--- the same 'one number per group' with a plain loop and dict ---")
totals, counts = {}, {}
for _, row in df.iterrows():
    totals[row["major"]] = totals.get(row["major"], 0) + row["average"]
    counts[row["major"]] = counts.get(row["major"], 0) + 1
print({m: round(totals[m] / counts[m], 1) for m in totals})
