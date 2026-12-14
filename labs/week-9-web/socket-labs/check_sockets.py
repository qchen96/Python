"""Self-check for the Sockets labs: runs your servers and clients and checks what they print.

Run it from this labs folder, with no other server running on port 5050 (Lab 1.6 also uses 8080):
    python check_sockets.py
Every line should say PASS. A FAIL line tells you which lab to look at again.
"""
import os
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
PY = sys.executable
ENV = dict(os.environ, PYTHONIOENCODING="utf-8")   # the same output on Windows and macOS
results = []


def check(name, ok, detail=""):
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"   ({detail})" if detail and not ok else ""))


def start(script, *args):
    """Start a server program in the background and wait until it prints its first line
    (for example "Echo server listening on 127.0.0.1:5050")."""
    proc = subprocess.Popen([PY, "-u", str(HERE / script), *args], cwd=HERE, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", env=ENV)
    proc.first_line = proc.stdout.readline()
    return proc


def run(script, *args, stdin=""):
    r = subprocess.run([PY, str(HERE / script), *args], cwd=HERE, input=stdin, text=True,
                       capture_output=True, timeout=30, encoding="utf-8", env=ENV)
    return r.stdout + r.stderr


def stop(proc):
    if os.name == "nt":    # also stop the child that a virtual environment's python.exe starts
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
    else:
        proc.terminate()
    try:
        out, _ = proc.communicate(timeout=5)
    except subprocess.TimeoutExpired:
        proc.kill()
        out, _ = proc.communicate()
    return proc.first_line + out


def lines_client(port, lines):
    """Connect, send newline-terminated lines, and return the lines that come back."""
    with socket.create_connection(("127.0.0.1", port), timeout=5) as s:
        reader = s.makefile("r", encoding="utf-8")
        replies = []
        for line in lines:
            s.sendall((line + "\n").encode("utf-8"))
            replies.append(reader.readline().rstrip("\n"))
        return replies


def port_in_use(port):
    with socket.socket() as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1", port)) == 0


if port_in_use(5050):
    sys.exit("Port 5050 is already in use. Stop that server first (Ctrl+C in its terminal).")

# Lab 1.1
out = run("bytes_demo.py")
check("Lab 1.1  bytes_demo.py: 11 characters become 12 bytes", "length: 11" in out and "length: 12" in out, out)
out = run("port_check.py", "5050")
check("Lab 1.1  port_check.py reports a closed port", "CLOSED" in out, out)

# Lab 1.2
server = start("echo_server.py")
check("Lab 1.2  echo_server.py starts listening on 5050", "listening on 127.0.0.1:5050" in server.first_line,
      server.first_line)
out = run("echo_client.py")
check("Lab 1.2  echo_client.py gets its message back", "Server replied: Hello, server!" in out, out)
out = stop(server)
check("Lab 1.2  the server saw 14 bytes", "Received 14 bytes" in out, out)

# Lab 1.3
server = start("line_server.py")
replies = lines_client(5050, ["one", "two", "three"])
check("Lab 1.3  line_server.py echoes every line separately", replies == ["Echo: one", "Echo: two", "Echo: three"], replies)
stop(server)

# Lab 1.4
server = start("threaded_echo_server.py")
a = socket.create_connection(("127.0.0.1", 5050), timeout=5)
b = socket.create_connection(("127.0.0.1", 5050), timeout=5)
b.sendall(b"from B\n")
reply_b = b.makefile("r", encoding="utf-8").readline().strip()
check("Lab 1.4  a second client is served while the first is still connected", reply_b == "Echo: from B", reply_b)
a.close(); b.close()
stop(server)

# Lab 1.5
server = start("broadcast_server.py")
a = socket.create_connection(("127.0.0.1", 5050), timeout=5)
b = socket.create_connection(("127.0.0.1", 5050), timeout=5)
time.sleep(0.5)
a.sendall(b"hi everyone\n")
got = b.makefile("r", encoding="utf-8").readline().strip()
check("Lab 1.5  broadcast_server.py relays A's message to B", got.endswith(": hi everyone"), got)
a.close(); b.close()
stop(server)

# Lab 1.6 (port 8080; on a server where another program, such as Tomcat, uses 8080, it is skipped)
if port_in_use(8080):
    print("SKIP  Lab 1.6  port 8080 is used by another program on this computer")
    print(f"\n{sum(results)} of {len(results)} checks passed (Lab 1.6 skipped).")
    sys.exit(0 if all(results) else 1)
server = start("hello_web_server.py")
with urllib.request.urlopen("http://127.0.0.1:8080/", timeout=5) as r:
    body = r.read().decode("utf-8")
check("Lab 1.6  hello_web_server.py answers a browser request with HTML", r.status == 200 and "<h1>" in body, body)
try:
    urllib.request.urlopen("http://127.0.0.1:8080/missing", timeout=5)
    check("Lab 1.6  an unknown path gets 404 Not Found", False, "got 200")
except urllib.error.HTTPError as e:
    check("Lab 1.6  an unknown path gets 404 Not Found", e.code == 404, e.code)
out = run("web_client.py")
check("Lab 1.6  web_client.py prints status 200", "200 OK" in out, out)
stop(server)

print(f"\n{sum(results)} of {len(results)} checks passed.")
sys.exit(0 if all(results) else 1)
