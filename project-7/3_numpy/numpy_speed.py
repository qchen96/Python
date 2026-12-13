"""
Part 3 - Why vectorize? A timing comparison.
Run:   python numpy_speed.py
(Your exact times will differ -- the ratio is what matters.)
"""
import time

import numpy as np

N = 1_000_000
rng = np.random.default_rng(seed=42)
prices = rng.uniform(1, 100, N)
quantities = rng.integers(1, 10, N)

# Pure-Python loop over the same data (converted to plain lists first)
p_list, q_list = prices.tolist(), quantities.tolist()
start = time.perf_counter()
total_loop = 0.0
for p, q in zip(p_list, q_list):
    total_loop += p * q
loop_seconds = time.perf_counter() - start

# Vectorized NumPy
start = time.perf_counter()
total_np = (prices * quantities).sum()
numpy_seconds = time.perf_counter() - start

print(f"loop  : {total_loop:,.2f} in {loop_seconds:.4f} s")
print(f"numpy : {total_np:,.2f} in {numpy_seconds:.4f} s")
print(f"NumPy was about {loop_seconds / numpy_seconds:.0f}x faster")
print("Same answer?", np.isclose(total_loop, total_np))
