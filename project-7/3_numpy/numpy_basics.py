"""
Part 3 - NumPy basics, one idea per section.
Run:   python numpy_basics.py
"""
import numpy as np

print("--- 1. A list is NOT a vector ---")
prices_list = [24.99, 18.50, 9.99]
print(prices_list * 2)                 # repeats the list!
prices = np.array(prices_list)
print(prices * 2)                      # doubles every element

print("\n--- 2. Creating arrays ---")
print(np.array([1, 2, 3]))
print(np.arange(0, 10, 2))             # like range(): start, stop (excluded), step
print(np.linspace(0, 1, 5))            # 5 evenly spaced numbers from 0 to 1 (inclusive)
print(np.zeros(3), np.ones(3))
a = np.array([[1, 2, 3], [4, 5, 6]])
print("shape:", a.shape, " ndim:", a.ndim, " size:", a.size, " dtype:", a.dtype)

print("\n--- 3. Vectorized arithmetic ---")
quantities = np.array([3, 10, 40])
revenue = prices * quantities        # element by element
print("revenue:", revenue)
print("with 8.875% tax:", np.round(revenue * 1.08875, 2))   # scalar 'broadcast' to every element

print("\n--- 4. Aggregations ---")
print("sum:", revenue.sum(), " mean:", round(revenue.mean(), 2),
      " min:", revenue.min(), " max:", revenue.max())
print("std:", round(revenue.std(), 2))
print("index of max (argmax):", revenue.argmax())

print("\n--- 5. Indexing and slicing ---")
temps = np.array([18, 21, 25, 30, 27, 22, 19])
print(temps[0], temps[-1], temps[2:5])
print(a[1, 2], a[:, 0], a[0])          # row 1 col 2; column 0; row 0

print("\n--- 6. Boolean masks: filtering without a loop ---")
hot = temps > 24
print("mask:", hot)
print("hot temps:", temps[hot])
print("how many hot days:", hot.sum())     # True counts as 1
print("between 20 and 28:", temps[(temps >= 20) & (temps <= 28)])

print("\n--- 7. Axis: aggregate down columns or across rows ---")
scores = np.array([[88, 92, 95],      # student 0: exam1, exam2, project
                   [72, 80, 80],      # student 1
                   [95, 98, 100]])    # student 2
print("per-student average (axis=1):", scores.mean(axis=1).round(2))
print("per-assessment average (axis=0):", scores.mean(axis=0).round(2))

print("\n--- 8. Missing values: NaN ---")
readings = np.array([12.0, np.nan, 15.0, 13.0])
print("mean:", readings.mean())             # nan -- NaN 'poisons' the result
print("nanmean:", np.nanmean(readings))     # ignores NaN
print("np.nan == np.nan ->", np.nan == np.nan)
print("isnan:", np.isnan(readings))
