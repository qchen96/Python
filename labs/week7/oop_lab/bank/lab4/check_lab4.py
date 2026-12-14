"""check_lab4.py - Lab Stop 4 checker.

Put this file (and checklib.py) in your lab4 folder - the one that contains
banking/, bank_report.py and bank_cli.py - then run:
    python check_lab4.py
"""
import os
import subprocess
import sys

from checklib import check, equal, summary

HERE = os.path.dirname(os.path.abspath(__file__))


def run(*args):
    return subprocess.run([sys.executable, *args], cwd=HERE, capture_output=True, text=True, timeout=30)


def t_import_quiet():
    r = run("-c", "import bank_report")
    if r.returncode != 0:
        raise AssertionError("import bank_report failed:\n" + r.stderr.strip()[-300:])
    equal(r.stdout, "")


def t_report_main():
    r = run("bank_report.py")
    equal(r.returncode, 0)
    if "Month-end total" not in r.stdout:
        raise AssertionError("running bank_report.py directly should still print the report")


def t_has_main():
    src = open(os.path.join(HERE, "bank_cli.py")).read()
    for needle in ("def main(", 'if __name__ == "__main__":', "argparse"):
        if needle not in src and needle.replace('"', "'") not in src:
            raise AssertionError(f"bank_cli.py is missing: {needle}")


def t_savings_run():
    r = run("bank_cli.py", "Ada", "2001", "--type", "savings", "--balance", "500",
            "--deposit", "100", "--withdraw", "50", "--month-end")
    equal(r.returncode, 0)
    lines = [ln.strip() for ln in r.stdout.strip().splitlines()]
    equal(lines[0], "Account 2001 (Ada): $561.00")
    equal([" ".join(ln.split()) for ln in lines[1:]], ["deposit +100.00", "withdraw -50.00", "interest +11.00"])


def t_checking_default():
    r = run("bank_cli.py", "Bo", "3001", "--balance", "20", "--withdraw", "70", "--month-end")
    equal(r.returncode, 0)
    equal(r.stdout.strip().splitlines()[0], "Account 3001 (Bo): -$65.00")


def t_error_exit():
    r = run("bank_cli.py", "Bo", "3001", "--withdraw", "500")
    equal(r.returncode, 1)
    equal(r.stderr.strip(), "Error: Overdraft limit exceeded")
    equal(r.stdout, "")


def t_bad_type():
    r = run("bank_cli.py", "Bo", "3001", "--type", "gold")
    equal(r.returncode, 2)
    if "invalid choice" not in r.stderr:
        raise AssertionError("argparse should reject --type gold with 'invalid choice'")


def t_help():
    r = run("bank_cli.py", "-h")
    equal(r.returncode, 0)
    for flag in ("--type", "--balance", "--deposit", "--withdraw", "--month-end"):
        if flag not in r.stdout:
            raise AssertionError(f"-h output does not mention {flag}")


check("import bank_report prints nothing (main() is guarded)", t_import_quiet)
check("python bank_report.py still prints the report", t_report_main)
check("bank_cli.py has def main(), the __main__ guard, and uses argparse", t_has_main)
check("savings account: deposit, withdraw, month end", t_savings_run)
check("checking is the default type; overdraft fee applied", t_checking_default)
check("errors print 'Error: ...' to stderr and exit with status 1", t_error_exit)
check("an invalid --type is rejected by argparse (exit status 2)", t_bad_type)
check("-h lists every option", t_help)
sys.exit(summary("Lab Stop 4"))
