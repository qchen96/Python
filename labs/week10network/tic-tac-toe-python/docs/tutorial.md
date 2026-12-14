# Networked Tic-Tac-Toe: A Hands-On Review of Network Programming

*CS612 and CS661, Fall 2026 — Seidenberg School of CSIS, Pace University*

## How to use this tutorial

You will build intuition for the core ideas of network programming by reading,
running and changing a small but complete multiplayer game. The project has a
Python server and a Java server, and Python and Java clients. They share no
code. They work together only because they follow the same written
**protocol** ([PROTOCOL.md](../PROTOCOL.md)). That is the central lesson:
on a network, programs cooperate through agreed messages, not shared code.

**If you know only Python**, read the Python code and treat the Java code as a
second opinion. Each Java listing sits next to the Python version that does
the same thing, and the appendix has a Python-to-Java phrase book. You never
need to write Java for the core exercises.

**If you know Python and Java**, compare the two columns. Notice where the
languages differ (JSON support, locks, integer types) and where networking is
identical (it always is: both call the same operating-system socket API).

Each section ends with a **Try it** box: things to run or change. Have the
project open while you read.

## 1. The project in one picture

```
   Python client ──┐                                ┌── Java client
  (client.py)      │  TCP 5612: newline-delimited   │  (TicTacToeClient)
                   ├──────── JSON messages ─────────┤
   Python GUI    ──┤                                │
  (gui_client.py)  │     ┌──────────────────────┐   │
                   └────►│  Server (Python OR   │◄──┘
                         │  Java): lobby, games,│
   UDP 5613: "DISCOVER"  │  rules, turn order   │
   broadcast ───────────►│                      │
   ◄──── "SERVER_INFO" ──└──────────────────────┘
```

* A **server** waits for clients, pairs them two by two into games, and is
  the single source of truth about every board (it is *authoritative*).
* A **client** shows the board, asks the human for a move, and sends it. It
  never decides whether a move is legal or who won; the server does.
* Clients find servers by shouting on the LAN with **UDP broadcast**, then
  play over a **TCP** connection.

### Quick start

```bash
cd java && javac -d out src/*.java && cd ..
python python/server.py                       # terminal 1
python python/client.py --name Alice          # terminal 2
java -cp java/out TicTacToeClient --name Bob  # terminal 3
```

> **Try it.** Start the Java server instead of the Python one. Nothing in the
> clients changes. Then run `python tests/run_tests.py` and read the list of
> 62 checks it performs.

### If java or javac fails: install a JDK

The Java programs need a **JDK** (Java Development Kit), version 17 or newer.
A JDK includes both `javac` (the compiler) and `java` (the runtime). First
check what you have:

```bash
java -version
javac -version
```

You need to install a JDK if either command:

- prints `'java' is not recognized as an internal or external command`
  (Windows) or `command not found` (macOS/Linux);
- prints `Unable to locate a Java Runtime` (macOS);
- shows a version below 17; or
- works for `java` but not for `javac` (you have only a runtime, not a JDK).

Install the free Eclipse Temurin JDK 21 (an OpenJDK build) in one of these ways:

| System | Command | Or download |
|---|---|---|
| Windows 10/11 | `winget install EclipseAdoptium.Temurin.21.JDK` | The `.msi` installer from adoptium.net. In the installer, turn on **Set JAVA_HOME** and **Add to PATH** |
| macOS | `brew install --cask temurin@21` (needs Homebrew) | The `.pkg` installer from adoptium.net |
| Ubuntu/Debian Linux | `sudo apt install openjdk-21-jdk` | — |

Then **close the terminal and open a new one**, because a terminal reads `PATH`
only when it starts. Run `java -version` and `javac -version` again; both
should report version 21. Now repeat the Quick start.

If Windows still says `'java' is not recognized`, the installer did not add
Java to `PATH`. Rerun the installer with **Add to PATH** turned on, or sign out
and back in.

You can also skip Java for now: the Python server and Python clients work on
their own. You can still play against classmates who run the Java versions.

## 2. IP addresses and ports

An **IP address** names a network interface (roughly: a computer on a
network). A **port** (0–65535) names one program's endpoint on that computer.
A TCP connection is identified by four numbers, the *4-tuple*:

```
(client IP, client port, server IP, server port)
e.g. (192.168.1.31, 56054, 192.168.1.20, 5612)
```

The server always uses port 5612. Each client gets a temporary
(**ephemeral**) port chosen by its operating system. That is why one server
port can carry many connections: every connection has a different 4-tuple.
You can see this in the server log:

```
09:53:27 client-192.168.56.1:56054 connection from 192.168.56.1:56054
09:53:27 client-127.0.0.1:56056 connection from 127.0.0.1:56056
```

Addresses worth knowing:

| Address | Meaning |
|---|---|
| `127.0.0.1` (`localhost`) | Loopback: this machine. Traffic never leaves the computer. |
| `0.0.0.0` (as a *bind* address) | "All my interfaces." The server listens on Wi-Fi, Ethernet and loopback at once. |
| `10.x.x.x`, `172.16–31.x.x`, `192.168.x.x` | Private ranges: home and campus LANs, not reachable directly from the Internet (NAT). |
| `255.255.255.255` | Limited broadcast: every host on this LAN segment. |

Port ranges: 0–1023 are *well-known* (HTTP 80, HTTPS 443, SSH 22); on Linux
and macOS, listening on them traditionally needs administrator (root) rights.
1024–49151 are *registered*;
49152–65535 are typically used for ephemeral ports. We chose 5612 and 5613
from the registered range.

> **Try it.** Start the server with `--host 127.0.0.1`. Can a classmate's
> client connect? Now use the default `0.0.0.0`. Find your IP with `ipconfig`
> (Windows) or `ip addr` / `ipconfig getifaddr en0` (Linux/macOS).

## 3. TCP vs UDP

| | TCP | UDP |
|---|---|---|
| Connection | Yes: 3-way handshake (SYN, SYN-ACK, ACK) before data | No: just send datagrams |
| Delivery | Reliable, in order, no duplicates (retransmits lost segments) | Best effort: may be lost, duplicated, reordered |
| Unit | A **byte stream** (no message boundaries!) | **Datagrams** (each `recvfrom` = one whole message) |
| Broadcast | Not possible (one-to-one) | Possible |
| Typical use | Web, email, SSH, games with turns, file transfer | DNS, DHCP, discovery, voice/video, fast-action games |

This project uses **both**, each where it fits:

* **TCP for the game.** A lost or reordered move would corrupt the game, and
  a turn-based game does not care about a few milliseconds of retransmission.
* **UDP for discovery.** We need to ask "is any server out there?" without
  knowing anyone's address. Only UDP can broadcast. If a discovery packet is
  lost, the user just tries again.

## 4. Sockets: the programming interface

A **socket** is the program's handle on one network endpoint. The calls are
the same in every language because every language wraps the same operating
system API (Berkeley sockets).

| Step | Server | Client |
|---|---|---|
| 1 | `socket()` create | `socket()` create |
| 2 | `bind((host, port))` claim an address | (OS picks an ephemeral port) |
| 3 | `listen()` start accepting | |
| 4 | `accept()` wait, returns a **new** socket per client | `connect((host, port))` 3-way handshake |
| 5 | `recv()` / `sendall()` | `sendall()` / `recv()` |
| 6 | `close()` | `close()` |

Note the subtle point in step 4: the *listening* socket is never used to talk.
Each `accept()` returns a *new connected* socket for one client, and the
listening socket goes back to waiting.

The server's accept loop (simplified from `server.py` / `TicTacToeServer.java`):

```python
# AF_INET = IPv4, SOCK_STREAM = TCP
listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
listener.bind(("0.0.0.0", 5612))
listener.listen()
while True:
    sock, addr = listener.accept()  # blocks until a client
    threading.Thread(target=handle_client,
                     args=(sock, addr, lobby, args),
                     daemon=True).start()
```

```java
// ServerSocket is always TCP (IPv4 or IPv6)
ServerSocket listener = new ServerSocket();
listener.bind(new InetSocketAddress("0.0.0.0", 5612));
// (bind also starts listening in Java)
while (true) {
    Socket s = listener.accept();  // blocks until a client
    Thread t = new Thread(() -> handleClient(s, lobby));
    t.setDaemon(true);
    t.start();
}
```

The client side:

```python
sock = socket.create_connection((host, port), timeout=10)
sock.settimeout(None)  # then: no time limit
send_msg(sock, {"type": "HELLO", "name": name,
                "version": 1})
```

```java
Socket socket = new Socket();
socket.connect(new InetSocketAddress(host, port), 10_000);
Protocol.send(socket.getOutputStream(),
    Protocol.msg("HELLO", "name", name, "version", 1));
```

Java names the two socket kinds differently (`ServerSocket` listens,
`Socket` talks); Python uses one `socket` class for both. `AF_INET` means IPv4
and `SOCK_STREAM` means TCP; `SOCK_DGRAM` would mean UDP.

> **Try it.** Start a client while no server is running. Python raises
> `ConnectionRefusedError`, Java throws `ConnectException`. Both mean the
> remote OS answered the SYN with a RST: "nobody is listening on that port."
> Now try a client with `--host 10.255.255.1`: the connect *times out*
> instead, because nothing answers at all. Refused and timed-out are different
> failures and both clients report them differently.

## 5. Client/server architecture: the server is the referee

In our design the server holds the real board and checks every move. Clients
are *thin*: they render what the server says. Why not let clients check moves
and simply tell each other the result?

* **Never trust the client.** Anyone can write a client (you will, in the
  lab). A modified client could claim "I win" or play two moves in a row. The
  server rejects it.
* **One source of truth.** Two clients that both compute the board could
  disagree (a bug, a lost message). With one authority, they cannot.
* **Simple clients.** A client in a new language only needs to send `MOVE`
  and draw `STATE`.

The Python client does check that a cell is free before sending, but only to
give the user a quick message. The server checks again. Client checks are for
**usability**; server checks are for **correctness and security**.

Alternatives exist: **peer-to-peer** (players connect to each other; hard
across NAT, no referee) and **hybrid** (server for matchmaking only). Most
online games use an authoritative server, exactly as here.

## 6. Designing an application protocol

A protocol answers four questions: *what messages exist, what is in each, in
which order may they appear, and what happens on error.* Read
[PROTOCOL.md](../PROTOCOL.md) now; it is two pages.

A full game, as a sequence diagram:

```
Client A (X)                  Server                  Client B (O)
    |-- HELLO {name:"Ada"} ---->|                            |
    |<-- WELCOME ---------------|                            |
    |<-- WAITING ---------------|                            |
    |                           |<---- HELLO {name:"Grace"} -|
    |                           |----- WELCOME ------------->|
    |<-- START {mark:"X"} ------|----- START {mark:"O"} ---->|
    |<-- STATE {turn:"X"} ------|----- STATE {turn:"X"} ---->|
    |-- MOVE {cell:4} --------->|                            |
    |<-- STATE {turn:"O"} ------|----- STATE {turn:"O"} ---->|
    |                           |<---------- MOVE {cell:0} --|
    |              ... until someone wins ...                |
    |<-- GAME_OVER -------------|----- GAME_OVER ----------->|
  close                       close                        close
```

Design decisions worth noticing:

1. **Version in the handshake.** `HELLO` carries `"version": 1`. A future
   server that speaks version 2 can refuse old clients politely instead of
   misbehaving.
2. **Every message has a `type`.** The receiver dispatches on it, like an
   `if/elif` chain or a Java `switch`.
3. **Ignore unknown fields.** A newer client may add fields; older servers
   skip them. This is how protocols evolve without breaking.
4. **The server sends the whole board (`STATE`), not just the last move.**
   Slightly larger messages, but a client can never get out of sync, and a
   client that joins late (a spectator, an exercise) needs no history.
5. **Errors are messages.** `ERROR` explains a rejected move but keeps the
   connection open; the client can try again.
6. **Each side is a state machine.** A client is in one of: *connecting →
   waiting → playing (my turn / their turn) → over*. Each message is legal
   only in some states (a `MOVE` while *waiting* gets an `ERROR`).

> **Try it.** Run `python python/raw_client.py` against a server and play a
> game by typing JSON. Send `{"type":"MOVE","cell":"4"}` and
> `{"type":"MOVE","cell":true}`. What does the server say? Why does it matter
> that the server checks the *type* of `cell`, not just its value?

## 7. Message framing: where does a message end?

This is the most common bug in student network code, so take your time.

**TCP delivers a stream of bytes, not a sequence of messages.** If the
client calls `send()` twice with 30 bytes each, the server might receive:

```
recv() -> 60 bytes        (both messages glued together)
recv() -> 17 bytes, then recv() -> 43 bytes   (split anywhere)
recv() -> 30 bytes, then 30 bytes            (what beginners expect)
```

All three happen in practice, especially across a real network. So the
protocol must say where each message ends. The three classic choices:

| Framing | How | Used by |
|---|---|---|
| Delimiter | End each message with a byte that cannot appear inside it | **TTT/1 (newline)**, SMTP, Redis, HTTP headers |
| Length prefix | Send the length first (e.g. 4 bytes), then that many bytes | HTTP/2, TLS records, most binary protocols |
| Fixed size | Every message has the same size | Some hardware protocols |

We use a newline because JSON can always be written on one line (a newline
inside a string is escaped as the two characters `\n`), and because it lets
humans type messages in `nc` or `raw_client.py`.

The receiver keeps a **buffer**: append what arrives, and cut off complete
lines:

```python
class LineReader:
    def __init__(self, sock):
        self.sock = sock
        self.buffer = b""

    def read_message(self):
        while True:
            newline = self.buffer.find(b"\n")
            if newline >= 0:  # a whole line is here
                line = self.buffer[:newline]
                self.buffer = self.buffer[newline + 1:]
                if line.strip():
                    return parse_message(line)
                continue
            if len(self.buffer) > MAX_LINE:
                raise ProtocolError("line too long")
            chunk = self.sock.recv(4096)  # wait for bytes
            if not chunk:
                return None  # peer closed (EOF)
            self.buffer += chunk
```

```java
public static Map<String, Object> read(InputStream in)
        throws IOException {
    // `in` is a BufferedInputStream: it buffers for us
    var line = new ByteArrayOutputStream();
    while (true) {
        int b = in.read();                       // one byte
        if (b == -1) return null;  // peer closed (EOF)
        if (b == '\n') break;  // end of message
        if (line.size() >= MAX_LINE)
            throw new ProtocolException("line too long");
        line.write(b);
    }
    String text = line.toString(UTF_8).strip();
    return (Map<String, Object>) Json.parse(text);
    // (real code also skips blank lines, checks "type")
}
```

Sending is the mirror image, and simpler: encode, add `\n`, send it all.
Note `sendall` (Python) rather than `send`: `send` may transmit only part of
the data and return how much it sent; `sendall` loops until everything is
handed to the operating system. Java's `OutputStream.write` always writes
everything.

```python
def send_msg(sock, msg):
    data = json.dumps(msg, separators=(",", ":")) + "\n"
    sock.sendall(data.encode("utf-8"))
```

```java
static void send(OutputStream out, Map<String,Object> msg)
        throws IOException {
    String data = Json.stringify(msg) + "\n";
    out.write(data.getBytes(StandardCharsets.UTF_8));
    out.flush();
}
```

`tests/run_tests.py` proves the framing works: it sends two messages in one
`sendall`, and one message split into two pieces 0.3 s apart, and checks that
both servers understand them.

> **Try it.** In `python/ttt_protocol.py`, replace `LineReader.read_message`
> with a naive version: `data = self.sock.recv(4096); return
> json.loads(data)`. Run the tests. Which ones fail, and why?

## 8. Serialization: JSON on the wire

**Serialization** turns an in-memory object into bytes; **deserialization**
turns bytes back into an object. We use JSON because it is text (readable in
logs and Wireshark), language-neutral, and built into Python.

| JSON | Python | Java (our `Json.java`) |
|---|---|---|
| `{"a": 1}` object | `dict` | `Map<String, Object>` |
| `[1, 2]` array | `list` | `List<Object>` |
| `"text"` | `str` | `String` |
| `4` | `int` | `Long` |
| `4.5` | `float` | `Double` |
| `true` / `false` | `True` / `False` | `Boolean` |
| `null` | `None` | `null` |

Two lessons hide in this table:

* **Java has no JSON in its standard library.** Real projects add Jackson or
  Gson. We wrote a small parser (`Json.java`, about 200 lines) so the project
  needs no downloads. Reading it is a good exercise in what "parsing" means.
* **Types do not line up perfectly.** In Python, `True` is an `int`
  (`isinstance(True, int)` is `True`!), so the Python server must reject
  booleans explicitly. In Java, a JSON integer arrives as `Long`, not `int`.
  Every cross-language protocol meets problems like this. The fix is to state
  types precisely in the protocol and validate them on receipt:

```python
# server.py
if (not isinstance(cell, int) or isinstance(cell, bool)
        or not 0 <= cell <= 8):
    return player.send(error_msg(
        "cell must be an integer from 0 to 8"))
```

```java
// TicTacToeServer.java
if (!(cellValue instanceof Long cellLong)
        || cellLong < 0 || cellLong > 8) {
    p.send(Protocol.error(
        "cell must be an integer from 0 to 8"));
    return;
}
```

Character encoding matters as soon as text crosses a wire: both sides must
agree on how characters become bytes. TTT/1 says **UTF-8**, so a player named
"José" or "李" works between Python and Java.

Alternatives to JSON: XML (verbose), Protocol Buffers / MessagePack (binary,
smaller and faster, need schemas or libraries), and Python's `pickle`, which
you must **never** use on network data: unpickling untrusted bytes can run
arbitrary code.

## 9. Concurrency on the server

A server must talk to many clients at once, but `recv()` and `accept()`
**block**: they wait until something happens. If the server handled one client
at a time, everyone else would freeze while it waited for that client's move.

### Thread per connection

Both of our servers start one thread per client. Each thread runs
`handle_client`: read a message, act on it, repeat. Blocking is fine, because
it blocks only that client's thread.

```
main thread:     accept() → start thread → accept() → start thread → ...
client thread 1:   read HELLO → join lobby → read MOVE → game.move() → ...
client thread 2:   read HELLO → join lobby → read MOVE → game.move() → ...
discovery thread:  recvfrom() → sendto() → recvfrom() → ...
```

### Race conditions and locks

Two threads touch the same `Game`: player X's thread and player O's thread.
Imagine both players send a move at the same instant and both threads check
"is the cell empty?" before either writes. Both could succeed: a **race
condition**. The fix is a **lock** (mutual exclusion): only one thread at a
time may run the code that reads and changes the board.

```python
class Game:
    def __init__(self, player_x, player_o):
        self.lock = threading.Lock()
        ...

    def move(self, player, cell):
        with self.lock:         # one move at a time
            if self.over: ...
            if player.mark != self.turn: ...
            self.board[cell] = player.mark
            ...
```

```java
static class Game {
    ...
    // synchronized: one thread at a time
    // runs this method on this Game
    synchronized void move(Player p, Object cell) {
        if (over) { ... }
        if (p.mark != turn) { ... }
        board[cell] = p.mark;
        ...
    }
}
```

Python's `with lock:` and Java's `synchronized` do the same thing: acquire on
entry, release on exit, even if an exception is thrown.

We need three kinds of locks. Look for each in both servers:

1. **The lobby lock**: so two arriving players cannot both grab the same
   waiting player.
2. **A lock per game**: moves are checked and applied one at a time.
3. **A send lock per player**: the opponent's thread also sends to you
   (`STATE` after their move). Without the lock, two `sendall` calls could
   interleave their bytes and corrupt the framing.

Python note for students who heard about the **GIL**: the global interpreter
lock stops two Python threads from running Python bytecode at the same
instant, but a thread can be switched out *between* any two bytecodes, so
`check-then-act` code still races. You still need locks.

### Alternatives you should know

* **asyncio (Python)**: one thread, many connections. Each `await` lets
  other connections run while this one waits. Scales to tens of thousands of
  connections. The accept loop becomes:

```python
async def handle(reader, writer):
    # readline(): asyncio does the framing for us
    while line := await reader.readline():
        msg = json.loads(line)
        ...
        writer.write(encode(reply))
        await writer.drain()

async def main():
    server = await asyncio.start_server(
        handle, "0.0.0.0", 5612)
    async with server:
        await server.serve_forever()
```

```java
// Java 21+: virtual threads are cheap,
// so thread-per-connection scales again.
while (true) {
    Socket s = listener.accept();
    Thread.startVirtualThread(() -> handleClient(s, lobby));
}
// Older alternative: java.nio Selector
// (one thread, many channels, like asyncio).
```

* **Thread pools** (`concurrent.futures.ThreadPoolExecutor`,
  `java.util.concurrent.ExecutorService`): limit the number of threads so a
  flood of connections cannot exhaust memory.
* `select` / `selectors`: the low-level event loop that asyncio and Java
  NIO are built on.

> **Try it.** In `server.py`, delete `with self.lock:` from `Game.move` (fix
> the indentation) and run the tests. They will probably still pass: races are
> rare and timing-dependent, which is what makes them dangerous. Now add
> `time.sleep(0.1)` between the "cell empty?" check and the assignment and
> write a raw-socket test where both players move at once.

## 10. Finding a server: UDP broadcast discovery

Typing IP addresses is error-prone. Our clients instead **broadcast** a UDP
datagram to `255.255.255.255:5613`, which every host on the LAN segment
receives. Servers answer by **unicast** to the sender. The client then knows
the server's IP from the *source address* of the reply; the server never has
to know its own IP.

```python
# client side (ttt_protocol.discover_servers, simplified)
udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
udp.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
udp.sendto(b'{"type":"DISCOVER","version":1}',
           ("255.255.255.255", 5613))
udp.settimeout(1.5)
data, (ip, port) = udp.recvfrom(2048)  # one whole datagram
info = json.loads(data)                 # SERVER_INFO
connect_to = (ip, info["tcp_port"])
```

```java
// client side (Protocol.discover, simplified)
DatagramSocket udp = new DatagramSocket();
udp.setBroadcast(true);
byte[] req = "{\"type\":\"DISCOVER\",\"version\":1}"
        .getBytes(StandardCharsets.UTF_8);
udp.send(new DatagramPacket(req, req.length,
        InetAddress.getByName("255.255.255.255"), 5613));
udp.setSoTimeout(1500);
DatagramPacket p = new DatagramPacket(new byte[2048], 2048);
udp.receive(p);                 // one whole datagram
String ip = p.getAddress().getHostAddress();
```

The server side is a loop in its own thread: `recvfrom`, check the message is
a `DISCOVER`, `sendto(reply, addr)`. Notice that UDP needs **no framing**: one
`sendto` is one datagram is one `recvfrom`.

Our clients also send the same request to `127.0.0.1`, so discovery works on a
single machine even when broadcast is blocked.

Limits of broadcast, and alternatives:

* Broadcasts **do not cross routers**. Two campus buildings are different
  subnets.
* Many Wi-Fi networks (campus, hotel, guest) enable **client isolation**:
  devices cannot see each other at all. Then neither discovery nor the game
  works between laptops; use a wired lab, a phone hotspot, or one machine.
* Real products use **multicast DNS / DNS-SD** (Bonjour, Avahi: "printers
  that just appear"), or SSDP (UPnP), both built on UDP multicast.

> **Try it.** Run `python python/client.py --list` while two classmates run
> servers with different `--name`s. Then look at the server's log line
> `discovery: answered ...`: which IP did your request come from?

## 11. Errors, timeouts and disconnects

On a network, failure is normal. Here is what each failure looks like to a
program, and what our code does:

| What happened | What `recv`/`read` does | Our response |
|---|---|---|
| Peer closed normally (`close()`, program exit) | Returns `b""` (Python) / `-1` (Java): **EOF** | Treat as "left the game" |
| Peer's process killed | The peer's OS closes the socket: usually EOF, sometimes a reset | Same |
| Peer crashed or network cable pulled | Nothing. `recv` waits forever (a **half-open** connection) | **Idle timeout** (300 s) |
| Peer sends garbage | Our parser raises `ProtocolError` | Send `ERROR`, close |
| Peer sends a 1 GB "line" | Buffer would grow forever | `MAX_LINE` = 4096 bytes |
| Nothing listening on the port | `connect` fails: refused | Client prints a clear message |
| Host unreachable / firewalled | `connect` hangs, then times out | 10 s connect timeout |

When one player leaves mid-game, the server must tell the other player.
Every handler thread ends in a `finally` block that runs no matter how the
loop ended (EOF, timeout, exception, `QUIT`):

```python
finally:
    lobby.leave(player)            # if still waiting
    if player.game is not None:
        player.game.player_left(player)   # opponent wins
    sock.close()
```

```java
} finally {
    lobby.leave(player);
    if (player.game != null)
        player.game.playerLeft(player);
    socket.close();
}
```

A real bug we found while building this project: the Java server first used
`try (socket) { ... } catch (ProtocolException e) { send ERROR }`.
Try-with-resources closes the socket **before** the `catch` block runs, so
the error message was never delivered. The automated test "invalid JSON gets
ERROR" caught it. Lesson: test the error paths, not only the happy path.

Timeouts in both languages:

```python
sock.settimeout(300)      # recv raises socket.timeout
```

```java
socket.setSoTimeout(300_000);  // read() then throws
```

Note that **TCP cannot tell "silent" from "dead"**. Without application data
or TCP keep-alives, a crashed peer is indistinguishable from a slow thinker.
That is why protocols use timeouts or periodic heartbeat (ping) messages.

> **Try it.** Start a game, then kill one client with Ctrl+C. What does the
> other client show? Kill a client with the Task Manager (Windows) or
> `kill -9` (macOS/Linux) instead. Any difference?

## 12. Firewalls and LAN problems

Most "my code doesn't work" reports in a networking lab are not code bugs.
Use this checklist, in order:

1. **Is the server running and listening on the right interface?** It must
   bind `0.0.0.0` (default), not `127.0.0.1`, to accept other machines.
   Check: `netstat -an | findstr 5612` (Windows) or `ss -ltn` / `lsof -i :5612`.
2. **Can you reach the machine at all?** `ping <server IP>` (some networks
   block ping, so a failure here is a hint, not proof).
3. **Can you reach the port?** Windows PowerShell:
   `Test-NetConnection <server IP> -Port 5612`. macOS/Linux:
   `nc -vz <server IP> 5612`.
4. **The firewall.** The first time Python or Java listens, Windows asks
   whether to allow it. Allow on **Private** networks. If you clicked Cancel,
   re-enable it under *Windows Security → Firewall → Allow an app*. macOS asks
   similarly ("Accept incoming network connections?"). Discovery also needs
   inbound **UDP** 5613 on the server.
5. **The network.** Same Wi-Fi? Client isolation (see section 10)? A VPN
   active on one laptop can route traffic elsewhere.
6. **Several IP addresses.** Laptops often have several interfaces (Wi-Fi,
   Ethernet, VirtualBox `192.168.56.1`, WSL, Docker, VPN). Discovery tells you
   which address answered; `--host` chooses explicitly.

To *see* the traffic, use **Wireshark** with the filter
`tcp.port == 5612 || udp.port == 5613`. Because our protocol is text, you can
read every message in the packet bytes. On Windows, capturing `127.0.0.1`
needs the *Npcap loopback adapter* (an option in the Npcap installer).

## 13. Security considerations

TTT/1 is a teaching protocol and is **not secure**. Knowing exactly why is
the point of this section.

| Threat | In TTT/1 | What we do / what real systems do |
|---|---|---|
| Eavesdropping | Everything is plaintext; anyone on the Wi-Fi can read it | Real systems use **TLS** (Python `ssl` module, Java `SSLSocket`) |
| Tampering / impersonation | No authentication; anyone can claim any name | Accounts, passwords, tokens over TLS |
| Cheating clients | Server is authoritative, validates turn, cell, type | Same principle in every online game |
| Malformed input | Parser errors caught; types and ranges checked; names cleaned | **Validate everything that crosses the network** |
| Memory exhaustion | `MAX_LINE` = 4096 bytes per message | Size limits on every input |
| Slow / idle clients holding resources | `HELLO` within 30 s, idle timeout 300 s | Timeouts everywhere |
| Connection floods (DoS) | One thread per connection, no limit | Exercise: cap connections, rate-limit per IP |
| Fake servers on the LAN | Any host can answer `DISCOVER` and claim to be a server | Authenticate servers (TLS certificates), or configure the address |
| Discovery amplification | Reply is small and only goes to the asker | Keep replies smaller than requests |
| Code execution via deserialization | JSON only; never `pickle`/Java serialization | Same |

Adding TLS is a small code change: wrap the socket after `accept()` or
before `connect()`.

```python
import ssl
ctx = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
ctx.load_cert_chain("server.crt", "server.key")
sock, addr = listener.accept()
sock = ctx.wrap_socket(sock, server_side=True)
# everything after this line is unchanged
```

```java
// Use SSLServerSocketFactory, not new ServerSocket()
SSLServerSocketFactory f = (SSLServerSocketFactory)
        SSLServerSocketFactory.getDefault();
ServerSocket listener = f.createServerSocket(5612);
// keystore set with -Djavax.net.ssl.keyStore=...
// everything after accept() is unchanged
```

TLS protects the *connection*. It does not stop a legitimate but malicious
client from sending bad moves; only server-side validation does that.

## 14. How the project is tested

`python tests/run_tests.py` is an **end-to-end** test: it runs the real
programs as separate processes, connected by real sockets, exactly as students
will. It checks:

* all 8 combinations of server language × X-client language × O-client
  language, each played to a win;
* draws, including a deliberately illegal move that must be rejected and
  retried;
* discovery with no `--host`;
* a client process killed mid-game (opponent must win by default);
* every kind of bad input from section 8 and section 11;
* TCP framing (two messages in one send, one message in two sends);
* three games running at the same time on each server.

The clients' `--bot` and `--moves` options exist for this purpose: a program
that needs a human cannot be tested automatically. Designing for testability
is part of designing a networked system.

## 15. Lab exercises

Pick according to your language. **P** = Python only is fine.

1. **(P) Protocol by hand.** Using `raw_client.py` (or `nc`), play a full
   game against a classmate using the terminal client. Capture it in
   Wireshark and identify the TCP handshake, your `MOVE`, and the `FIN`s.
2. **(P) Chat.** Add a `CHAT {text}` message: the client sends it, the server
   forwards it to the opponent as `CHAT {from, text}`. Update PROTOCOL.md
   first. Why must the server limit and clean `text`?
3. **(P) Rematch.** After `GAME_OVER`, let both players send `REMATCH`; if
   both do, start a new game with marks swapped instead of closing.
4. **(P) Spectators.** Add `HELLO {role:"spectator", game:N}`. Spectators get
   every `STATE` of game N. Which locks need to change?
5. **(P) Length-prefixed framing.** Write `ttt2` that sends a 4-byte
   big-endian length before each JSON message (`struct.pack("!I", n)`). What
   becomes easier, and what becomes impossible (hint: `nc`)?
6. **(P) asyncio server.** Rewrite `server.py` with `asyncio.start_server`.
   Run `tests/run_tests.py` against it (change the server command). Do you
   still need locks?
7. **(P) Robustness.** Limit the server to 50 connections, and at most 5 per
   client IP. Write a test that opens 60 connections.
8. **(P or Java) TLS.** Generate a self-signed certificate with
   `openssl req -x509 -newkey rsa:2048 -nodes -keyout server.key -out server.crt -days 30`
   and add an `--tls` option to the Python server and client.
9. **(Java)** Port `gui_client.py` to Java Swing. Remember the rule: never
   block the event thread; use `SwingUtilities.invokeLater`.
10. **(Any language)** Write a client in a language that is new to you
    (JavaScript/Node, C#, Go, Rust) from PROTOCOL.md alone, and play against
    the Python client. This is the real test of a protocol specification.

## 16. Review questions

1. Why can one server port (5612) serve many clients at once?
2. A student's server works on `localhost` but nobody else can connect. Give
   three possible causes.
3. Why does the game use TCP but discovery use UDP? Could discovery use TCP?
4. A client sends `{"type":"MOVE","cell":4}\n` and the server's first `recv`
   returns `{"type":"MO`. Is something broken? What should the server do?
5. Why does `Player.send` need a lock, given that `Game.move` already has one?
6. In Python, `isinstance(True, int)` is `True`. Which bug would the server
   have without the `isinstance(cell, bool)` check?
7. How does a server tell the difference between a player who is thinking
   and a player whose laptop died?
8. Name two ways a malicious client could attack the server and the defence
   against each in our code.
9. Why does the client learn the server's IP from the reply's source
   address instead of from a field inside `SERVER_INFO`?
10. Why must both sides agree on UTF-8?

<details><summary>Short answers</summary>

1. Connections are identified by the 4-tuple; each client has a different
   (IP, ephemeral port).
2. Server bound to `127.0.0.1`; firewall blocking the port; different
   network / client isolation (or wrong IP among several interfaces).
3. Only UDP supports broadcast; TCP needs a known address first. Discovery
   could use TCP only by scanning addresses, which is slow and rude.
4. No; TCP is a stream. Keep the bytes in a buffer and wait for the newline.
5. Not every send happens inside `Game.move`. `Game.start` runs in the
   *second* player's thread without the game lock, and your own thread sends
   you `ERROR` replies (e.g. for an unknown message type). Two threads writing
   to one socket at once could interleave their bytes and break the framing.
6. `{"cell": true}` would be accepted as cell 1 (`True == 1`).
7. It cannot, from TCP alone; it uses an idle timeout (or heartbeats).
8. Huge line → `MAX_LINE`; never sending → timeouts; illegal moves →
   server-side validation; garbage JSON → `ProtocolError` and disconnect.
9. The server may have several IPs and may not know which one the client can
   reach; the source address is the one that just worked.
10. Otherwise non-ASCII names turn into garbage or cause decode errors; bytes
    on the wire have no meaning without an agreed encoding.

</details>

## Appendix: Python-to-Java phrase book

| Python | Java (as used in this project) |
|---|---|
| `x = 5` | `int x = 5;` (every variable has a declared type) |
| `def f(a, b):` | `static int f(int a, String b) { ... }` |
| `class Player:` + `__init__` | `class Player { Player(...) { ... } }` (constructor) |
| `self.name` | `this.name` (usually just `name`) |
| `None` | `null` |
| `dict` | `Map<String, Object>` (`LinkedHashMap` keeps insertion order) |
| `list` | `List<Object>` (`ArrayList`) |
| `f"Game {n}"` | `"Game " + n` or `String.format("Game %d", n)` |
| `if x is None:` | `if (x == null)` |
| `isinstance(v, int)` | `v instanceof Long` (or `v instanceof Long n` to also name it) |
| `try: ... except E as e: ... finally:` | `try { ... } catch (E e) { ... } finally { ... }` |
| `with lock:` | `synchronized (lock) { ... }` or a `synchronized` method |
| `threading.Thread(target=f, args=(a,)).start()` | `new Thread(() -> f(a)).start();` (`() -> ...` is a lambda) |
| `sock.sendall(data)` | `out.write(bytes); out.flush();` |
| `sock.recv(4096)` returns `b""` at EOF | `in.read()` returns `-1` at EOF |
| `sock.settimeout(30)` | `socket.setSoTimeout(30_000)` (milliseconds) |
| `json.dumps(d)` / `json.loads(s)` | `Json.stringify(m)` / `Json.parse(s)` (our class) |
| `"abc".encode("utf-8")` | `"abc".getBytes(StandardCharsets.UTF_8)` |
| `python server.py` | `javac -d out src/*.java` then `java -cp out TicTacToeServer` |
| `switch` via `if/elif` or `match` | `switch (x) { case "A" -> ...; default -> ...; }` |
