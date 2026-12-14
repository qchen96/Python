# Area Server: a first network program (start here)

A gentle introduction to network programming in Python and Java, to do
**before** the Networked Tic-Tac-Toe project in the folder above. A client
sends the radius of a circle; a server replies with its area. The arithmetic
is one line, so everything else in the code is networking: sockets, ports, a
tiny protocol, threads, and the options that decide how client and server
connect. The Python and Java programs speak the same protocol, so any client
works with any server.

| File | What it is |
|---|---|
| [step1_server.py](step1_server.py) / [step1_client.py](step1_client.py) | The smallest possible server and client: one request, then exit |
| [area_server.py](area_server.py) | The real server: thread per client, plus `--mode single` and `--mode limited` |
| [area_client.py](area_client.py) | The real client: interactive or `--radius 1 2 3`; one connection or `--mode per-request` |
| [java/src/](java/src/) | The same four programs in Java (JDK 17+): `Step1Server`, `Step1Client`, `AreaServer`, `AreaClient`, plus `build.bat` / `build.sh` |
| [original/](original/) | The first versions (Python and Java), kept unchanged for the "find the bugs" discussion (tutorial section 10) |
| [tests/run_tests.py](tests/run_tests.py) | 70 automatic end-to-end checks, including all four Python/Java pairings |
| [docs/tutorial.md](docs/tutorial.md) / [docs/tutorial.docx](docs/tutorial.docx) | The student tutorial, Python and Java side by side |
| [docs/AreaServer-Intro-Networking.pptx](docs/AreaServer-Intro-Networking.pptx) | The lecture slides (27 slides) |
| [docs/lab-run.mp4](docs/lab-run.mp4) | 5-minute narrated lab run: step 1, the real server, then two lab PCs (test the path, connect, threads) |

Requirements: Python 3.8 or newer; a JDK 17 or newer for the Java programs.
Nothing else to install. On macOS/Linux type `python3` where this page says
`python`.

## Quick start (two terminals in this folder)

```bash
python area_server.py
```

```bash
python area_client.py
```

Type radii; `q` quits. The server prints how other computers can reach it.

The Java versions (compile once; `java\build.bat` on Windows does the same):

```bash
javac -d java/out java/src/*.java
java -cp java/out AreaServer
java -cp java/out AreaClient
```

Mix freely: a Java client with the Python server, or the other way round.

## Options

The Python and Java programs take the same options.

| Program | Options |
|---|---|
| `area_server.py`, `AreaServer` | `--host` (bind address: `0.0.0.0` every network, the default; `127.0.0.1` this computer only), `--port` (8000), `--mode single \| thread \| limited`, `--max-clients` (10), `--delay` seconds per answer, `--idle-timeout` seconds (300), `--ipv6` |
| `area_client.py`, `AreaClient` | `--host` (127.0.0.1), `--port` (8000), `--mode session \| per-request`, `--radius R [R ...]`, `--timeout` seconds (10) |

Good classroom demos:

```bash
python area_server.py --mode single --delay 5    # then start 2-3 clients: they queue
python area_server.py --delay 5                  # thread per client: they don't
python area_client.py --mode per-request --radius 1 2 3   # a new client port per request
java -cp java/out AreaClient --radius 1 2.5      # Java client, Python server
python ../python/raw_client.py --port 8000       # type the protocol by hand
```

## Protocol

One line of UTF-8 text each way, ending in a newline. The client sends a
radius (`2.5`); the server answers with the area (`19.634954084936208`) or
`ERROR <reason>`. Many requests may share one connection; `quit` or closing
the connection ends it. Blank lines are ignored.

## Tests

```bash
python tests/run_tests.py
```

Compiles the Java code, starts real servers (Python on ports 8701-8707, Java
on 8801-8807, and the step 1 programs on 8000 if it is free) and checks all
four server/client language pairings, bad input, message framing, bind
addresses, idle timeouts, IPv6, a killed client, and the timing of `single`,
`thread` and `limited` modes. Expected last line: `70/70 checks passed.`
Without `javac` the Java checks are skipped.
