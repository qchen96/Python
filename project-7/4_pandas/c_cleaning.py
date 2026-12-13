"""
Part 4 - Example C: finding and fixing missing values and duplicates.
Run (from this folder):   python c_cleaning.py
"""
from pathlib import Path

import pandas as pd

df = pd.read_csv(Path(__file__).with_name("gradebook.csv"))
print(f"Loaded {len(df)} rows")

print("\n--- 1. How much is missing? ---")
print(df.isna().sum())                 # NaN count per column

print("\n--- 2. Which rows are duplicates? ---")
print(df[df.duplicated(keep=False)])   # keep=False shows every copy
print("duplicate rows:", df.duplicated().sum())

print("\n--- 3. Remove exact duplicates ---")
df = df.drop_duplicates().reset_index(drop=True)
print("rows now:", len(df))

print("\n--- 4a. Option A: drop rows that have any missing score ---")
dropped = df.dropna(subset=["exam1", "exam2", "project"])
print("rows if we drop:", len(dropped), "->", dropped["student"].tolist())

print("\n--- 4b. Option B: fill a missing score with that column's mean ---")
filled = df.copy()
for col in ["exam2", "project"]:
    filled[col] = filled[col].fillna(filled[col].mean().round(1))
print(filled[["student", "exam2", "project"]])

print("\n--- 4c. Option C: fill with the mean of the student's OWN major ---")
by_major = df.copy()
by_major["exam2"] = by_major["exam2"].fillna(
    by_major.groupby("major")["exam2"].transform("mean").round(1))
print(by_major[["student", "major", "exam2"]])
