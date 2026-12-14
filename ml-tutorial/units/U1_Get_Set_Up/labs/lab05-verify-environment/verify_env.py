"""Lab 5 - Verify your machine-learning environment (CS612, ML Tutorial v13).

Run:  python verify_env.py
Checks every library the tutorial uses, the compute device, a tensor operation,
a tiny pandas/matplotlib round trip, and (if present) the MNIST data folder.
"""
import importlib
import os
import platform
import sys

PACKAGES = [  # (import name, pip name)
    ("numpy", "numpy"), ("pandas", "pandas"), ("scipy", "scipy"),
    ("matplotlib", "matplotlib"), ("seaborn", "seaborn"), ("sklearn", "scikit-learn"),
    ("torch", "torch"), ("torchvision", "torchvision"), ("PIL", "pillow"),
    ("cv2", "opencv-python"), ("jupyterlab", "jupyterlab"), ("ipykernel", "ipykernel"),
]

print("=" * 56)
print("CS612 ML TUTORIAL v13 - ENVIRONMENT CHECK")
print("=" * 56)
print(f"Python       : {sys.version.split()[0]}  ({platform.system()} {platform.machine()})")

missing = []
for mod, pip_name in PACKAGES:
    try:
        m = importlib.import_module(mod)
        print(f"  ok  {pip_name:<14} {getattr(m, '__version__', '?')}")
    except ImportError:
        print(f"  --  {pip_name:<14} MISSING  ->  pip install {pip_name}")
        missing.append(pip_name)

import torch  # noqa: E402

# torch.accelerator (PyTorch 2.6+) finds CUDA, Apple MPS, Intel XPU ... in one call
acc = torch.accelerator.current_accelerator() if torch.accelerator.is_available() else None
device = acc if acc is not None else torch.device("cpu")
print(f"\nCompute device: {device}" + ("" if acc else "  (CPU mode - expected on a VM)"))

torch.manual_seed(0)
x = torch.randn(3, 3, device=device)
print(f"Tensor test   : 3x3 random matrix, sum = {x.sum().item():+.4f}")

import pandas as pd  # noqa: E402
import matplotlib  # noqa: E402
matplotlib.use("Agg")                     # no window needed; works over SSH and in containers
import matplotlib.pyplot as plt  # noqa: E402

df = pd.DataFrame({"Name": ["Alice", "Bob", "Charlie", "David"], "Score": [85, 90, 78, 92]})
plt.figure(figsize=(5, 3))
plt.bar(df["Name"], df["Score"], color="#2E75B6")
plt.title("Student Scores")
plt.tight_layout()
plt.savefig("scores.png", dpi=100)
print(f"Plot test     : scores.png written ({os.path.getsize('scores.png'):,} bytes)")

data_dir = os.environ.get("ML_DATA", os.path.expanduser("~/machine-learning-bundle/data"))
mnist_raw = os.path.join(data_dir, "MNIST", "raw")
if os.path.isdir(mnist_raw):
    print(f"MNIST data    : found in {mnist_raw} ({len(os.listdir(mnist_raw))} files)")
else:
    print(f"MNIST data    : not found in {data_dir} (Lab 8 downloads it)")

print("=" * 56)
print("ALL CHECKS PASSED" if not missing else f"MISSING: {' '.join(missing)}")
sys.exit(1 if missing else 0)
