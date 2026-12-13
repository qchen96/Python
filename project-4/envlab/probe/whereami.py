"""whereami.py - EnvLab probe: which Python is running, and where will 'import' look?

Run it with ANY python (system, or a venv's) and compare the answers.
"""
import os
import sys

home = os.path.expanduser("~")


def short(p):
    """Show paths under your home folder as ~/... to keep lines short."""
    return p.replace(home, "~") if p else p


print(f"interpreter   : {short(sys.executable)}")
print(f"version       : {sys.version.split()[0]}")
print(f"sys.prefix    : {short(sys.prefix)}")
print(f"base_prefix   : {short(sys.base_prefix)}")
print(f"in a venv?    : {sys.prefix != sys.base_prefix}")
print(f"VIRTUAL_ENV   : {short(os.environ.get('VIRTUAL_ENV', '(not set)'))}")
print(f"PYTHONPATH    : {short(os.environ.get('PYTHONPATH', '(not set)'))}")
print("PATH (first 3):")
for folder in os.environ.get("PATH", "").split(os.pathsep)[:3]:
    print(f"    {short(folder)}")
print("sys.path (where import looks, in order):")
for i, folder in enumerate(sys.path):
    print(f"  {i}. {short(folder) or '(script folder)'}")
try:
    import greeter
    print(f"greeter       : version {greeter.__version__} from {short(os.path.dirname(greeter.__file__))}")
except ModuleNotFoundError:
    print("greeter       : NOT importable from this interpreter")
