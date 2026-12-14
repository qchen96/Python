# Networked Tic-Tac-Toe — CS612 / CS661 hands-on networking project

Two servers (Python and Java) and three clients (Python terminal, Python GUI,
Java terminal) that all speak one documented wire protocol,
[TTT/1](PROTOCOL.md). Any client can play against any other client through
either server, on one machine or across a LAN.

**New to network programming? Start with [areaServer/](areaServer/)**: a
gentle introductory project (a tiny client/server that computes the area of
a circle, in Python and Java) with its own tutorial and slides. It covers
sockets, ports, threads and connection options before this project adds
protocols, games and discovery.

| Folder / file | What it is |
|---|---|
| [areaServer/](areaServer/) | The introductory project: do it first |
| [PROTOCOL.md](PROTOCOL.md) | The wire protocol: newline-delimited JSON over TCP, plus UDP broadcast discovery |
| [python/](python/) | `server.py`, `client.py`, `gui_client.py` (tkinter), `raw_client.py` (type protocol messages by hand), `ttt_protocol.py` (shared code) |
| [java/](java/) | `src/TicTacToeServer.java`, `src/TicTacToeClient.java`, `src/Protocol.java`, `src/Json.java` (tiny JSON parser), `build.bat` / `build.sh` |
| [tests/run_tests.py](tests/run_tests.py) | Automatic end-to-end tests: every server × client-language pairing, draws, discovery, disconnects, bad input, concurrent games |
| [demo.bat](demo.bat) / [demo.sh](demo.sh) | One-command demos |
| [docs/tutorial.md](docs/tutorial.md) / [docs/tutorial.docx](docs/tutorial.docx) | The student tutorial (Python-first, Java side by side) |
| [docs/TicTacToe-Networking.pptx](docs/TicTacToe-Networking.pptx) | 75-minute lecture/lab slide deck |
| [docs/how-to-run.mp4](docs/how-to-run.mp4) | 4-minute narrated video: run the server and two clients on Windows, play in class, host for a group |

## Requirements

* **Python 3.8+** (tested with 3.14). Standard library only; `gui_client.py`
  needs tkinter, which is included with the python.org installers. (On Linux:
  `sudo apt install python3-tk`.)
* **JDK 17+** for the Java programs (tested with OpenJDK 21). No libraries;
  JSON is handled by the 200-line `Json.java`.
  If `java` or `javac` is not found, see "If java or javac fails: install a JDK" in
  the tutorial (section 1) for how to install a JDK.
* Nothing else.

On macOS/Linux type `python3` where this page says `python`.

## Quick start (one computer, three terminals)

Build the Java code once:

```bash
cd java
javac -d out src/*.java
```

(or run `java\build.bat` on Windows, `sh java/build.sh` on macOS/Linux)

Terminal 1 — a server (pick one):

```bash
python python/server.py
```

```bash
java -cp java/out TicTacToeServer
```

Terminal 2 and Terminal 3 — two clients, in any mix:

```bash
python python/client.py --name Alice
```

```bash
java -cp java/out TicTacToeClient --name Bob
```

```bash
python python/gui_client.py --name Carol
```

Without `--host` the clients find the server by UDP broadcast. If that fails
(firewall, campus Wi-Fi), give the address: `--host 192.168.1.20 --port 5612`.
On one machine `--host 127.0.0.1` always works. Type cells 1–9; `q` quits.

Windows shortcut: `demo.bat` (Python server) or `demo.bat java` (Java server)
opens three windows. macOS/Linux: `sh demo.sh` lets you play against a Java
bot.

## Playing across a LAN

1. On the server machine, find its IP address: `ipconfig` (Windows),
   `ipconfig getifaddr en0` (macOS) or `ip addr` (Linux).
2. Start the server there. Allow it through the firewall when asked (Windows
   shows a "Windows Defender Firewall" prompt the first time Python/Java
   listens; tick **Private networks**).
3. On other machines run a client with no arguments (discovery), or with
   `--host <server IP>`. Use `--list` to see every server that answers.

Several class groups can run servers on the same LAN: give each a name
(`--name "Table 4"`) and pick by `--host`, or run on a different port
(`--port 6000`).

## Talking to a server by hand

```bash
python python/raw_client.py --host 127.0.0.1 --port 5612
```

Then type protocol lines such as `{"type":"HELLO","name":"me","version":1}`.
`ncat`/`nc`/`telnet` work too. This is the best way to see that the protocol
is just text.

## Running the tests

```bash
python tests/run_tests.py
```

Compiles the Java code, starts both servers on test ports 5701/5702 (UDP
5711/5712), and runs 62 checks, including all 8 server × X-language ×
O-language combinations, draws, discovery, killed clients, malformed messages,
TCP framing edge cases, and three simultaneous games. Add `-v` to see every
client's output and the server logs. Expected last line: `62/62 checks passed.`

## Command-line options

| Program | Options |
|---|---|
| servers | `--host` (bind address, default `0.0.0.0`), `--port` (5612), `--name`, `--discovery-port` (5613), `--no-discovery`, `--idle-timeout` seconds (300) |
| clients | `--host`, `--port`, `--name`, `--discovery-port`, `--list`, `--bot` (auto-play first free cell), `--moves 4,0,8` (scripted cells 0–8), `--delay` seconds |

The Python and Java programs accept the same options.
