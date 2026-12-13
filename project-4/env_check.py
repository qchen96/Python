# Submit a Word/pdf file with documentation and screen captures 
# showing how you succeded in execting the "CS661 Python Environments 
# EnvLab project" in file "CS661_Python_Environments_EnvLab_Tutorial.pdf" 
# with resource file "envlab_kit.zip".
# Due Oct 7

"""Lab 1 solution - Where is my Python, and how did the OS find it?

Run it twice: once with NO virtual environment active, once after
activating a venv, and compare the output.
"""
import os
import shutil
import sys

# Task 1: which interpreter is running this file, and which version?
print("Python version :", sys.version.split()[0])
print("Interpreter    :", sys.executable)

# Task 2: am I inside a virtual environment?
# In a venv, sys.prefix points at the venv folder; sys.base_prefix
# still points at the "real" Python installation it was created from.
in_venv = sys.prefix != sys.base_prefix
print("Inside a venv? :", in_venv)

# Task 3: list the PATH folders in search order (first match wins).
# os.pathsep is ':' on macOS/Linux and ';' on Windows.
print("\nPATH search order:")
for i, folder in enumerate(os.environ.get("PATH", "").split(os.pathsep), start=1):
    print(f"  {i:2}. {folder}")

# Task 4: which file would the shell run for the command 'python'?
# (shutil.which does the same left-to-right PATH search the shell does.)
for cmd in ("python", "python3", "pip"):
    print(f"which {cmd:7} -> {shutil.which(cmd)}")

# Task 5: read a custom environment variable with a safe default.
# Java: System.getenv("CS661_MODE")  -> may return null
mode = os.environ.get("CS661_MODE", "dev")
print("\nCS661_MODE     :", mode)

# Task 6 (bonus): where does 'import' look for modules?
print("\nFirst 3 entries of sys.path (module search order):")
for p in sys.path[:3]:
    print("  ", repr(p))
