"""
check_lab.py - compares the output of gradebook.py with expected_output.txt.

Run it in the VS Code terminal from the debug_lab folder:
    python check_lab.py
It never changes your files.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent

def main():
    result = subprocess.run([sys.executable, str(HERE / "gradebook.py")],
                            capture_output=True, text=True, cwd=HERE)
    if result.returncode != 0:
        print("gradebook.py stopped with an error. The last lines were:\n")
        print("\n".join(result.stderr.strip().splitlines()[-4:]))
        print("\nRead the error, then go back to the lab handout.")
        return

    expected = (HERE / "expected_output.txt").read_text(encoding="utf-8").splitlines()
    actual = result.stdout.splitlines()
    wrong = 0
    for i in range(max(len(expected), len(actual))):
        want = expected[i] if i < len(expected) else "(no line)"
        got = actual[i] if i < len(actual) else "(no line)"
        if want != got:
            wrong += 1
            print(f"Line {i + 1}:")
            print(f"  expected: {want}")
            print(f"  got:      {got}")
    if wrong == 0:
        print("PASS: the report matches expected_output.txt exactly.")
    else:
        print(f"\n{wrong} line(s) differ. Keep debugging.")


if __name__ == "__main__":
    main()
