"""
Run this FIRST:   python check_setup.py
It checks that every package used in this tutorial can be imported,
and prints which Python interpreter is running it (so you can see
whether your virtual environment is active).
"""
import importlib
import sys

print("Python executable:", sys.executable)
print("Python version   :", sys.version.split()[0])
print()

ok = True
for name in ["numpy", "pandas", "matplotlib", "pytest"]:
    try:
        module = importlib.import_module(name)
        print(f"  [OK]      {name:<11} {module.__version__}")
    except ImportError:
        ok = False
        print(f"  [MISSING] {name:<11} -> run:  python -m pip install {name}")

print()
print("All set -- you are ready to start!" if ok else
      "Install the missing package(s), then run this check again.")
