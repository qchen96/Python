"""End-to-end tests for the area servers and clients, in Python and Java.

    python tests/run_tests.py          # from the areaServer folder
    python tests/run_tests.py -v       # also print the server logs

Compiles the Java code, starts real servers (Python on ports 8701-8709, Java
on 8801-8809), talks to them with both real clients and with raw sockets, and
checks the answers, including every server/client language pairing.
Needs Python 3.8+ and a JDK 17+ (the Java checks are skipped without javac).
"""

import math
import os
import re
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PY = sys.executable
VERBOSE = "-v" in sys.argv
JAVA_OUT = os.path.join(ROOT, "java", "out")

SERVER = {"Python": [PY, "-u", "area_server.py"],
          "Java": ["java", "-cp", JAVA_OUT, "AreaServer"]}
CLIENT = {"Python": [PY, "area_client.py"],
          "Java": ["java", "-cp", JAVA_OUT, "AreaClient"]}
STEP1_SERVER = {"Python": [PY, "-u", "step1_server.py"], "Java": ["java", "-cp", JAVA_OUT, "Step1Server"]}
STEP1_CLIENT = {"Python": [PY, "step1_client.py"], "Java": ["java", "-cp", JAVA_OUT, "Step1Client"]}
BASE_PORT = {"Python": 8700, "Java": 8800}

results = []
servers = []


def check(name, ok, detail=""):
    results.append(ok)
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + ("" if ok or not detail else f"\n         {detail}"))


def wait_for_port(port, host="127.0.0.1", seconds=10):
    deadline = time.time() + seconds
    while time.time() < deadline:
        try:
            socket.create_connection((host, port), timeout=0.5).close()
            return True
        except OSError:
            time.sleep(0.1)
    return False


def start_server(lang, offset, *extra):
    port = BASE_PORT[lang] + offset
    # Logs go to a file: an unread pipe would fill up and block the server's print().
    log = tempfile.TemporaryFile("w+", encoding="utf-8")
    proc = subprocess.Popen([*SERVER[lang], "--port", str(port), *extra],
                            stdout=log, stderr=subprocess.STDOUT, text=True)
    servers.append((lang, port, extra, proc, log))
    if not wait_for_port(port):
        raise RuntimeError(f"{lang} server on port {port} did not start")
    return port


def run_client(lang, *args, stdin=None):
    p = subprocess.run([*CLIENT[lang], *args], input=stdin, capture_output=True, text=True, timeout=40)
    return p.returncode, p.stdout + p.stderr


def area(r):
    return math.pi * r * r


def same(text, r):
    """Is text a number equal to the area of radius r? (Python and Java may format it differently.)"""
    try:
        return math.isclose(float(text), area(r), rel_tol=1e-12, abs_tol=1e-12)
    except ValueError:
        return False


def areas_in(output):
    """The numbers printed after '-> area' by either client."""
    return [float(x) for x in re.findall(r"-> area (\S+)", output)]


def has_areas(output, *radii):
    got = areas_in(output)
    return len(got) == len(radii) and all(math.isclose(g, area(r), rel_tol=1e-12) for g, r in zip(got, radii))


class Raw:
    """A test client that sends exactly the bytes we choose."""

    def __init__(self, port, host="127.0.0.1"):
        self.sock = socket.create_connection((host, port), timeout=5)
        self.file = self.sock.makefile("r", encoding="utf-8")

    def send(self, data):
        self.sock.sendall(data.encode("utf-8"))

    def line(self):
        return self.file.readline().strip()

    def close(self):
        self.file.close()
        self.sock.close()


def timed_clients(port, n):
    """n clients connect at the same moment and each asks once. Returns (seconds, replies)."""
    replies = []

    def one():
        c = Raw(port)
        c.sock.settimeout(20)
        c.send("1\n")
        replies.append(c.line())
        c.close()

    start = time.time()
    threads = [threading.Thread(target=one) for _ in range(n)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return time.time() - start, replies


def lan_address():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
            probe.connect(("10.255.255.255", 1))
            ip = probe.getsockname()[0]
            return None if ip.startswith(("127.", "0.")) else ip
    except OSError:
        return None


def build_java():
    if not shutil.which("javac"):
        print("javac not found: skipping the Java programs (install a JDK 17+ to test them).\n")
        return False
    src = os.path.join(ROOT, "java", "src")
    files = [os.path.join(src, f) for f in os.listdir(src) if f.endswith(".java")]
    p = subprocess.run(["javac", "-d", JAVA_OUT, *files], capture_output=True, text=True)
    if p.returncode != 0:
        print("Java compile failed:\n" + p.stdout + p.stderr)
        sys.exit(1)
    print("Compiled the Java programs into java/out.\n")
    return True


# ------------------------------------------------------------------ test groups

def test_step1(langs):
    print("Step 1 programs, every server/client pairing (fixed port 8000):")
    if wait_for_port(8000, seconds=0.2):
        check("step1 programs (skipped: port 8000 is busy)", True)
        return
    for s in langs:
        for c in langs:
            srv = subprocess.Popen(STEP1_SERVER[s], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            time.sleep(1.0 if s == "Python" else 1.5)   # let it start (connecting to test would use up its one accept)
            p = subprocess.run(STEP1_CLIENT[c], input="2\n", capture_output=True, text=True, timeout=20)
            out, _ = srv.communicate(timeout=15)
            m = re.search(r"Area from server:\s*(\S+)", p.stdout)
            check(f"step1: {s} server, {c} client: area of radius 2, then the server exits",
                  bool(m) and same(m.group(1), 2) and srv.returncode == 0 and "radius 2.0" in out,
                  p.stdout + p.stderr + out)


def test_clients(server_lang, client_lang, port):
    tag = f"{server_lang} server, {client_lang} client"
    code, out = run_client(client_lang, "--port", str(port), "--radius", "1", "2.5", "10")
    check(f"{tag}: session mode, three answers on one connection",
          code == 0 and has_areas(out, 1, 2.5, 10) and out.count("[connected") == 1, out)
    code, out = run_client(client_lang, "--port", str(port), "--mode", "per-request", "--radius", "1", "2")
    ports = re.findall(r"\[connected: this client is \S+ port (\d+)", out)
    check(f"{tag}: per-request mode, a new client port for each radius",
          code == 0 and len(ports) == 2 and ports[0] != ports[1] and has_areas(out, 1, 2), out)
    code, out = run_client(client_lang, "--port", str(port), stdin="3\n\nhello\nq\n")
    check(f"{tag}: interactive: typed radius, blank line, bad input, q",
          code == 0 and has_areas(out, 3) and "ERROR radius must be a number" in out, out)


def test_client_errors(client_lang):
    code, out = run_client(client_lang, "--port", "8799", "--radius", "1")
    check(f"{client_lang} client, no server: friendly message, exit code 1",
          code == 1 and "No server is listening" in out, out)
    code, out = run_client(client_lang, "--host", "no-such-host.invalid", "--port", "8701", "--radius", "1")
    check(f"{client_lang} client, unknown host name: friendly message, exit code 1",
          code == 1 and "Unknown host" in out, out)


def test_protocol(lang, port):
    c = Raw(port)
    finite = "ERROR radius must be a finite number >= 0"
    for request, expected in [("abc", "ERROR radius must be a number"), ("1d", "ERROR radius must be a number"),
                              ("-1", finite), ("nan", finite), ("inf", finite), ("1e999", finite),
                              ("0", 0), ("1e1", 10), (".5", 0.5), ("+2", 2)]:
        c.send(request + "\n")
        got = c.line()
        ok = got == expected if isinstance(expected, str) else same(got, expected)
        check(f"{lang} server: request {request!r} -> {expected if isinstance(expected, str) else 'area'}",
              ok, f"got {got!r}")
    c.send("\n\n2\n")
    check(f"{lang} server: blank lines are ignored", same(c.line(), 2))
    c.send("3\r\n")
    check(f"{lang} server: Windows line ending \\r\\n works", same(c.line(), 3))
    c.send("1\n2\n")
    check(f"{lang} server: two requests in one send() get two replies", same(c.line(), 1) and same(c.line(), 2))
    c.send("1")
    time.sleep(0.3)
    c.send(".5\n")
    check(f"{lang} server: a request split across two send() calls is put back together", same(c.line(), 1.5))
    c.send("quit\n")
    check(f"{lang} server: 'quit' makes the server close the connection", c.file.readline() == "")
    c.close()


def test_config(lang, client_lang):
    port = start_server(lang, 2, "--host", "127.0.0.1")
    lan = lan_address()
    if lan:
        try:
            socket.create_connection((lan, port), timeout=3).close()
            reachable = True
        except OSError:
            reachable = False
        check(f"{lang} server --host 127.0.0.1: unreachable through the LAN address {lan}", not reachable)
    code, out = run_client(client_lang, "--port", str(port), "--radius", "4")
    check(f"{lang} server --host 127.0.0.1: reachable as 127.0.0.1", code == 0 and has_areas(out, 4), out)

    port = start_server(lang, 3, "--idle-timeout", "1")
    c = Raw(port)
    t0 = time.time()
    closed = c.file.readline() == ""
    check(f"{lang} server --idle-timeout 1: a silent client is disconnected after about 1 s",
          closed and 0.8 < time.time() - t0 < 4)
    c.close()

    if socket.has_ipv6:
        try:
            port = start_server(lang, 4, "--ipv6")
        except RuntimeError as e:
            check(f"{lang} server --ipv6 (skipped: {e})", True)
            return
        for host in ("::1", "127.0.0.1"):
            code, out = run_client(client_lang, "--host", host, "--port", str(port), "--radius", "1")
            check(f"{lang} server --ipv6: a client connecting to {host} is served",
                  code == 0 and has_areas(out, 1), out)


def test_concurrency(lang):
    for offset, mode, extra, low, high in [(5, "thread", [], 0.9, 1.8),
                                           (6, "single", [], 2.9, 4.5),
                                           (7, "limited", ["--max-clients", "2"], 1.9, 2.9)]:
        port = start_server(lang, offset, "--mode", mode, "--delay", "1", *extra)
        took, replies = timed_clients(port, 3)
        ok = low <= took <= high and len(replies) == 3 and all(same(r, 1) for r in replies)
        check(f"{lang} server --mode {' '.join([mode, *extra])}: 3 answered in {took:.1f} s "
              f"(expected {low:g}-{high:g} s)", ok, str(replies))
    port = BASE_PORT[lang] + 7
    c = Raw(port)
    c.send("1\n")
    c.line()
    c.close()
    took, replies = timed_clients(port, 2)
    check(f"{lang} server --mode limited: slots are given back (later clients still served quickly)",
          took < 2.5 and len(replies) == 2, f"{took:.1f} s {replies}")


def test_killed_client(lang, port, client_lang):
    c = Raw(port)
    c.send("1\n")
    c.line()
    linger = struct.pack("HH" if os.name == "nt" else "ii", 1, 0)   # linger on, 0 seconds
    c.sock.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, linger)
    c.close()                       # SO_LINGER 0: close with a reset, like a crashed program
    time.sleep(0.5)
    code, out = run_client(client_lang, "--port", str(port), "--radius", "5")
    check(f"{lang} server survives a client killed mid-session", code == 0 and has_areas(out, 5), out)


def main():
    os.chdir(ROOT)
    langs = ["Python", "Java"] if build_java() else ["Python"]

    test_step1(langs)

    main_port = {s: start_server(s, 1) for s in langs}
    print("\nEvery server/client pairing:")
    for s in langs:
        for c in langs:
            test_clients(s, c, main_port[s])
    print("\nClient error messages:")
    for c in langs:
        test_client_errors(c)

    for s in langs:
        print(f"\nProtocol details, {s} server (raw sockets):")
        test_protocol(s, main_port[s])

    for s in langs:
        other = "Java" if s == "Python" and "Java" in langs else "Python"
        print(f"\nConfiguration, {s} server ({other} client): bind address, idle timeout, IPv6:")
        test_config(s, other)

    for s in langs:
        print(f"\nConcurrency, {s} server: 3 clients at once, each answer takes 1 s (--delay 1):")
        test_concurrency(s)

    print("\nClient killed in the middle of a session:")
    for s in langs:
        test_killed_client(s, main_port[s], s)

    passed = sum(results)
    print(f"\n{passed}/{len(results)} checks passed.")
    return passed == len(results)


if __name__ == "__main__":
    ok = False
    try:
        ok = main()
    finally:
        for lang, port, extra, proc, log in servers:
            proc.kill()
            proc.wait()
            if VERBOSE:
                log.seek(0)
                print(f"\n--- {lang} server log, port {port} {' '.join(extra)} ---\n{log.read()}")
            log.close()
    sys.exit(0 if ok else 1)
