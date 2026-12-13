"""
Part 4 - Example B: load a CSV, explore it, select and filter.
Run (from this folder):   python b_explore_select.py
"""
from pathlib import Path

import pandas as pd

df = pd.read_csv(Path(__file__).with_name("gradebook.csv"))
print("=== head(3) ===")
print(df.head(3))
print("\n=== info() ===")
df.info()                       # info() prints by itself; it returns None
print("\n=== describe() ===")
print(df.describe().round(2))

print("\n=== Selecting columns ===")
print(df["exam1"].head(3))                         # one column  -> Series
print(df[["student", "exam1"]].head(3))            # list of columns -> DataFrame

print("\n=== loc (by label) vs iloc (by position) ===")
print(df.loc[2, "student"])                        # row label 2, column 'student'
print(df.iloc[0, 0])                               # first row, first column
print(df.loc[0:2, ["student", "major"]])           # loc slices INCLUDE the end label
print(df.iloc[0:2, 0:2])                           # iloc slices EXCLUDE the end position

print("\n=== Boolean filtering ===")
print(df[df["exam1"] >= 90][["student", "exam1"]])
cs_strong = df[(df["major"] == "CS") & (df["exam1"] > 80)]
print(cs_strong[["student", "major", "exam1"]])
print(df[df["major"].isin(["IS", "Data Science"])]["student"].tolist())

print("\n=== Sorting and counting ===")
print(df.sort_values("exam1", ascending=False)[["student", "exam1"]].head(3))
print(df["major"].value_counts())
print("unique majors:", df["major"].unique().tolist(), "->", df["major"].nunique())
