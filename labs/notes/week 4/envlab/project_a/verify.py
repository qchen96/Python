"""Checkpoint for project_a: am I running in THIS project's own venv with the right greeter?"""
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
expected_venv = here / ".venv"
wanted = (here / "requirements.txt").read_text().split("==")[1].strip()

ok = True
if Path(sys.prefix).resolve() != expected_venv.resolve():
    print(f"FAIL  interpreter belongs to {sys.prefix}, not {expected_venv}")
    ok = False
else:
    print("PASS  running this project's own .venv")
try:
    import greeter
    if greeter.__version__ == wanted:
        print(f"PASS  greeter {greeter.__version__} matches requirements.txt")
    else:
        print(f"FAIL  greeter {greeter.__version__} installed, requirements.txt wants {wanted}")
        ok = False
except ModuleNotFoundError:
    print("FAIL  greeter is not installed in this environment")
    ok = False
print("ALL CHECKS PASSED" if ok else "FIX THE FAILURES ABOVE")
