"""check_labs.py - run the labs of Tutorials 1 to 5 on this computer (your laptop or your server).

It looks for the lab folders the tutorials use (sockets, web-apis, flask, rest, ml_service) in one
folder, copies them to a temporary place (so nothing of yours changes), and runs each self-check,
test suite and contract test. Missing folders are skipped, and so is any check whose port (5000, 5050,
8001; Lab 1.6 also 8080) is already used by another program, for example on a server that runs Tomcat.

Run:  python check_labs.py ~/nwt          (on the server)
      python check_labs.py C:\\nwt          (on Windows)
"""
import os
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PY = sys.executable
ENV = dict(os.environ, PYTHONIOENCODING="utf-8")
results = []
skipped = []


def busy(port):
    with socket.socket() as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1", port)) == 0


def free(name, port):
    """True if the step's port is free; otherwise note the step as skipped."""
    if busy(port):
        skipped.append(name)
        print(f"SKIP  {name:46s} port {port} is used by another program here")
        return False
    return True


def step(name, args, cwd, timeout=300):
    start = time.time()
    r = subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8", env=ENV, timeout=timeout)
    ok = r.returncode == 0
    results.append(ok)
    last = (r.stdout + r.stderr).strip().splitlines()[-1:] or [""]
    print(f"{'PASS' if ok else 'FAIL'}  {name:46s} {time.time() - start:5.1f} s   {last[0][:60]}")
    if not ok:
        print("      " + "\n      ".join((r.stdout + r.stderr).strip().splitlines()[-12:]))


def stop(p):
    """Stop a server and every process it started (Flask's reloader; on Windows, a venv's real python)."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"], capture_output=True)
    else:
        os.killpg(p.pid, signal.SIGKILL)       # the server runs in its own process group
    p.wait()


def serve(cwd, script, port=5000):
    p = subprocess.Popen([PY, script], cwd=cwd, env=ENV, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                         start_new_session=(os.name != "nt"))
    end = time.time() + 60
    while time.time() < end:
        with socket.socket() as s:
            if s.connect_ex(("127.0.0.1", port)) == 0:
                return p
        time.sleep(0.3)
    stop(p)
    raise SystemExit(f"the server in {cwd} did not start on port {port}")


def main(base):
    work = Path(tempfile.mkdtemp(prefix="nwt-check-"))
    found = []
    for name in ("sockets", "web-apis", "flask", "rest", "ml_service"):
        if (base / name).is_dir():
            shutil.copytree(base / name, work / name, ignore=shutil.ignore_patterns(
                "__pycache__", ".pytest_cache", "instance", "models", "site", "venv", ".venv"))
            found.append(name)
    print(f"Lab folders found in {base}: {', '.join(found) or 'none'}\n")
    try:
        if "sockets" in found and free("Tutorial 1  check_sockets.py", 5050):
            step("Tutorial 1  check_sockets.py", [PY, "check_sockets.py"], work / "sockets")
        if "web-apis" in found and free("Tutorial 2  tests against the fake API", 8001):
            step("Tutorial 2  tests against the fake API", [PY, "-m", "pytest", "-q"], work / "web-apis")
        if "flask" in found:
            step("Tutorial 3  tests of the Flask site", [PY, "-m", "pytest", "-q"], work / "flask" / "campus_site")
        if "rest" in found:
            step("Tutorial 4  tests of the Tasks API", [PY, "-m", "pytest", "-q"], work / "rest" / "tasks_api")
            if free("Tutorial 4  contract test (running service)", 5000):
                p = serve(work / "rest" / "tasks_api", "app.py")
                try:
                    step("Tutorial 4  contract test (running service)", [PY, "check_tasks_api.py"], work / "rest")
                finally:
                    stop(p)
        if "ml_service" in found:
            ml = work / "ml_service"
            step("Tutorial 5  train the models", [PY, "train_models.py"], ml)
            step("Tutorial 5  tests of the ML service", [PY, "-m", "pytest", "-q"], ml)
            if free("Tutorial 5  contract test (running service)", 5000):
                p = serve(ml, "app.py")
                try:
                    step("Tutorial 5  contract test (running service)", [PY, "check_ml_service.py"], ml)
                finally:
                    stop(p)
    finally:
        time.sleep(1)
        shutil.rmtree(work, ignore_errors=True)
    note = f" ({len(skipped)} skipped: a port was in use)" if skipped else ""
    print(f"\n{sum(results)} of {len(results)} checks passed{note}.")
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / "nwt").expanduser().resolve())
