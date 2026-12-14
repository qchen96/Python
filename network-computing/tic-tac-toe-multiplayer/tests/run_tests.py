"""End-to-end tests: real servers, real clients, real sockets on 127.0.0.1.

    python tests/run_tests.py            # from the project folder
    python tests/run_tests.py -v         # also print every client's output

What it does
  1. compiles the Java code (javac) into java/out
  2. starts the Python server and the Java server on test ports
  3. plays complete games for every combination
         server {Python, Java} x player X {Python, Java} x player O {Python, Java}
     plus draw games, LAN discovery, and an opponent who disconnects
  4. sends deliberately bad messages over a raw socket and checks each server
     rejects them (wrong turn, taken cell, "4" instead of 4, bad JSON, ...)
  5. runs three games at the same time on each server (concurrency)
Exit code 0 = everything passed.
"""

import json
import os
import socket
import subprocess
import sys
import threading
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY_DIR = os.path.join(ROOT, "python")
JAVA_SRC = os.path.join(ROOT, "java", "src")
JAVA_OUT = os.path.join(ROOT, "java", "out")
PY = [sys.executable, "-u"]                       # -u: unbuffered output, so we see lines at once

SERVERS = {   # name: (tcp port, discovery port)
    "Python": (5701, 5711),
    "Java": (5702, 5712),
}
VERBOSE = "-v" in sys.argv
results = []


def check(name, ok, detail=""):
    results.append(ok)
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f"  -- {detail}" if detail and not ok else ""))


class Proc:
    """A child process whose output lines are collected by a background thread."""

    def __init__(self, cmd, cwd):
        self.p = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                  stdin=subprocess.DEVNULL, text=True, encoding="utf-8")
        self.lines = []
        threading.Thread(target=self._pump, daemon=True).start()

    def _pump(self):
        for line in self.p.stdout:
            self.lines.append(line.rstrip("\n"))

    def wait_for(self, text, timeout=15):
        deadline = time.time() + timeout
        while time.time() < deadline:
            if any(text in line for line in self.lines):
                return True
            if self.p.poll() is not None and not any(text in line for line in self.lines):
                time.sleep(0.2)
                return any(text in line for line in self.lines)
            time.sleep(0.05)
        return False

    def output(self):
        return "\n".join(self.lines)

    def stop(self):
        if self.p.poll() is None:
            self.p.kill()
        self.p.wait()


def server_cmd(lang, port, dport, name):
    common = ["--port", str(port), "--discovery-port", str(dport), "--name", name, "--idle-timeout", "20"]
    if lang == "Python":
        return PY + ["server.py"] + common, PY_DIR
    return ["java", "-cp", JAVA_OUT, "TicTacToeServer"] + common, ROOT


def client_cmd(lang, args):
    if lang == "Python":
        return PY + ["client.py"] + args, PY_DIR
    return ["java", "-cp", JAVA_OUT, "TicTacToeClient"] + args, ROOT


def play_game(server, x_lang, o_lang, x_args=(), o_args=(), use_discovery=False):
    """Start client X, wait until it is in the lobby, start client O, wait for both to finish."""
    port, dport = SERVERS[server]
    where = (["--discovery-port", str(dport)] if use_discovery
             else ["--host", "127.0.0.1", "--port", str(port)])
    x = Proc(*client_cmd(x_lang, where + ["--name", f"{x_lang}-X", "--bot"] + list(x_args)))
    if not x.wait_for("Waiting for an opponent"):
        x.stop()
        return x, None
    o = Proc(*client_cmd(o_lang, where + ["--name", f"{o_lang}-O", "--bot"] + list(o_args)))
    for proc in (x, o):
        try:
            proc.p.wait(timeout=30)
        except subprocess.TimeoutExpired:
            proc.stop()
    time.sleep(0.2)   # let the output thread catch the last lines
    if VERBOSE:
        print("    --- X output ---\n    " + x.output().replace("\n", "\n    "))
        print("    --- O output ---\n    " + o.output().replace("\n", "\n    "))
    return x, o


def result_line(proc):
    if proc is None:
        return "(not started)"
    return next((l for l in proc.lines if l.startswith("RESULT:")), "(no RESULT line)")


# ------------------------------------------------------------------ raw-socket helpers

class Raw:
    """A hand-driven protocol client for testing the servers' error handling."""

    def __init__(self, port, name):
        self.sock = socket.create_connection(("127.0.0.1", port), timeout=5)
        self.file = self.sock.makefile("r", encoding="utf-8", newline="\n")
        if name is not None:
            self.send({"type": "HELLO", "name": name, "version": 1})

    def send(self, msg):
        data = msg if isinstance(msg, str) else json.dumps(msg)
        self.sock.sendall((data + "\n").encode("utf-8"))

    def recv(self):
        line = self.file.readline()
        return json.loads(line) if line else None

    def recv_until(self, kind):
        while True:
            m = self.recv()
            if m is None or m["type"] == kind:
                return m

    def close(self):
        # The makefile() object holds its own reference; the OS socket is only
        # really closed when both are closed.
        self.file.close()
        self.sock.close()


def protocol_tests(server):
    port = SERVERS[server][0]
    # Handshake must start with HELLO
    r = Raw(port, None)
    r.send({"type": "MOVE", "cell": 0})
    m = r.recv()
    check(f"{server}: message before HELLO is rejected", m and m["type"] == "ERROR", m)
    r.close()
    r = Raw(port, None)
    r.send({"type": "HELLO", "name": "old", "version": 99})
    m = r.recv()
    check(f"{server}: wrong protocol version is rejected", m and m["type"] == "ERROR", m)
    r.close()

    a = Raw(port, "Ann")
    check(f"{server}: WELCOME after HELLO", a.recv()["type"] == "WELCOME")
    check(f"{server}: WAITING in lobby", a.recv()["type"] == "WAITING")
    a.send({"type": "MOVE", "cell": 0})
    m = a.recv()
    check(f"{server}: MOVE before the game starts is rejected", m["type"] == "ERROR", m)
    b = Raw(port, "Bob")
    b.recv_until("STATE")
    m = a.recv_until("START")
    check(f"{server}: first player is X", m["mark"] == "X" and m["opponent"] == "Bob", m)
    a.recv_until("STATE")

    b.send({"type": "MOVE", "cell": 4})
    m = b.recv()
    check(f"{server}: move out of turn is rejected", m["type"] == "ERROR", m)
    for bad in ('"4"', "4.0", "true", "9", "-1", "null"):
        a.send('{"type":"MOVE","cell":%s}' % bad)
        m = a.recv()
        check(f"{server}: cell {bad} is rejected", m["type"] == "ERROR", m)
    a.send("this is not json")
    m = a.recv()
    check(f"{server}: invalid JSON gets ERROR", m["type"] == "ERROR", m)
    # The server closes after a protocol error; Bob should be told Ann left.
    m = b.recv_until("GAME_OVER")
    check(f"{server}: opponent of a misbehaving client wins by default",
          m and m["reason"] == "opponent_left" and m["winner"] == "O", m)
    a.close()
    b.close()

    # Unknown message type and occupied cell (connection survives)
    a, b = Raw(port, "Cy"), Raw(port, "Di")
    a.recv_until("STATE")
    b.recv_until("STATE")
    a.send({"type": "CHAT", "text": "hi"})
    m = a.recv()
    check(f"{server}: unknown message type gets ERROR", m["type"] == "ERROR", m)
    a.send({"type": "MOVE", "cell": 4, "extra_field": "ignored"})
    m = a.recv()
    check(f"{server}: legal move gets STATE (extra fields ignored)",
          m["type"] == "STATE" and m["board"] == "....X...." and m["turn"] == "O", m)
    b.recv()
    b.send({"type": "MOVE", "cell": 4})
    m = b.recv()
    check(f"{server}: occupied cell is rejected", m["type"] == "ERROR", m)
    b.send({"type": "QUIT"})
    m = a.recv_until("GAME_OVER")
    check(f"{server}: QUIT ends the game for the opponent", m and m["reason"] == "opponent_left", m)
    a.close()
    b.close()

    # Framing: two messages in one TCP segment, and one message split across two segments
    c, d = Raw(port, "Ed"), Raw(port, "Flo")
    c.recv_until("STATE")
    d.recv_until("STATE")
    c.sock.sendall(b'{"type":"MOVE","cell":0}\n{"type":"MOVE","cell":1}\n')
    m1, m2 = c.recv(), c.recv()
    check(f"{server}: two messages in one send() are both handled",
          m1["type"] == "STATE" and m2["type"] == "ERROR", (m1, m2))
    d.recv()
    d.sock.sendall(b'{"type":"MO')
    time.sleep(0.3)
    d.sock.sendall(b'VE","cell":8}\n')
    m = d.recv()
    check(f"{server}: a message split across two send() calls is reassembled",
          m["type"] == "STATE" and m["board"] == "X.......O", m)
    c.close()
    m = d.recv_until("GAME_OVER")
    check(f"{server}: closing the socket mid-game ends it for the opponent",
          m and m["reason"] == "opponent_left", m)
    d.close()


def concurrency_test(server):
    """Six clients -> three games played at the same time, interleaved."""
    port = SERVERS[server][0]
    clients = [Raw(port, f"P{i}") for i in range(6)]
    games = []
    for i in range(0, 6, 2):
        x, o = clients[i], clients[i + 1]
        mx, mo = x.recv_until("START"), o.recv_until("START")
        x.recv_until("STATE")
        o.recv_until("STATE")
        games.append((x, o, mx["game"]))
    ids = {g[2] for g in games}
    check(f"{server}: three simultaneous games get distinct ids", len(ids) == 3, ids)
    # X plays 0,1,2 (wins on the top row); O plays 3,4. Interleave the three games.
    script = [("x", 0), ("o", 3), ("x", 1), ("o", 4), ("x", 2)]
    last = {}
    for who, cell in script:
        for x, o, _ in games:
            mover = x if who == "x" else o
            mover.send({"type": "MOVE", "cell": cell})
        for x, o, gid in games:
            last[gid] = (x.recv(), o.recv())   # both players hear about every move
    ok = all(mx["type"] == mo["type"] == "GAME_OVER" and mx["winner"] == "X"
             and mx["board"] == "XXXOO...." for mx, mo in last.values())
    for c in clients:
        c.close()
    check(f"{server}: three interleaved games all finished correctly", ok, last)


def main():
    print("Compiling Java ...")
    os.makedirs(JAVA_OUT, exist_ok=True)
    sources = [os.path.join(JAVA_SRC, f) for f in os.listdir(JAVA_SRC) if f.endswith(".java")]
    subprocess.run(["javac", "-d", JAVA_OUT] + sources, check=True)

    servers = {}
    try:
        for lang, (port, dport) in SERVERS.items():
            proc = Proc(*server_cmd(lang, port, dport, f"Test {lang} server"))
            servers[lang] = proc
            if not proc.wait_for("Listening"):
                print(proc.output())
                sys.exit(f"{lang} server did not start")
        print("Servers running: Python on 5701, Java on 5702\n")

        print("Full games, every language combination (bots take the first free cell; X wins):")
        for server in SERVERS:
            for x_lang in ("Python", "Java"):
                for o_lang in ("Python", "Java"):
                    x, o = play_game(server, x_lang, o_lang)
                    ok = result_line(x).startswith("RESULT: WIN") and result_line(o).startswith("RESULT: LOSE")
                    check(f"{server} server: {x_lang} X vs {o_lang} O", ok,
                          f"X: {result_line(x)} | O: {result_line(o)}")

        print("\nDraw games (scripted moves; O's first move is illegal on purpose and is retried):")
        draw_x = ["--moves", "0,2,3,7,8"]
        draw_o = ["--moves", "0,1,4,5,6"]   # 0 is taken -> ERROR -> client plays 1 next
        for server, x_lang, o_lang in (("Python", "Java", "Python"), ("Java", "Python", "Java")):
            x, o = play_game(server, x_lang, o_lang, draw_x, draw_o)
            ok = result_line(x).startswith("RESULT: DRAW") and result_line(o).startswith("RESULT: DRAW")
            ok = ok and "already taken" in o.output()
            check(f"{server} server: draw, {x_lang} X vs {o_lang} O", ok,
                  f"X: {result_line(x)} | O: {result_line(o)}")

        print("\nLAN discovery (no --host; clients broadcast on UDP):")
        for server, x_lang, o_lang in (("Python", "Java", "Python"), ("Java", "Python", "Java")):
            x, o = play_game(server, x_lang, o_lang, use_discovery=True)
            ok = result_line(x).startswith("RESULT: WIN") and result_line(o).startswith("RESULT: LOSE")
            ok = ok and f"Test {server} server" in x.output()
            check(f"discover {server} server: {x_lang} X vs {o_lang} O", ok,
                  f"X: {result_line(x)} | O: {result_line(o)}")

        print("\nOpponent disconnects mid-game:")
        for server, x_lang, o_lang in (("Python", "Python", "Java"), ("Java", "Java", "Python")):
            port = SERVERS[server][0]
            x = Proc(*client_cmd(x_lang, ["--host", "127.0.0.1", "--port", str(port), "--bot", "--delay", "0.5"]))
            x.wait_for("Waiting for an opponent")
            o = Proc(*client_cmd(o_lang, ["--host", "127.0.0.1", "--port", str(port), "--bot", "--delay", "30"]))
            o.wait_for("Waiting for X")
            time.sleep(1.5)           # X has moved; O is "thinking" for 30 s
            o.stop()                   # kill O's process: the OS closes its socket
            try:
                x.p.wait(timeout=10)
            except subprocess.TimeoutExpired:
                x.stop()
            time.sleep(0.2)
            check(f"{server} server: {x_lang} X wins when {o_lang} O is killed",
                  result_line(x) == "RESULT: WIN (opponent_left)", result_line(x))

        print("\nProtocol error handling (raw sockets):")
        for server in SERVERS:
            protocol_tests(server)

        print("\nConcurrency (three games at once):")
        for server in SERVERS:
            concurrency_test(server)
    finally:
        for proc in servers.values():
            proc.stop()
        if VERBOSE:
            for lang, proc in servers.items():
                print(f"\n--- {lang} server log ---\n{proc.output()}")

    passed = sum(results)
    print(f"\n{passed}/{len(results)} checks passed.")
    sys.exit(0 if passed == len(results) else 1)


if __name__ == "__main__":
    main()
