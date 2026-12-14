# Your First Network Program: The Area Server

*CS612 and CS661, Fall 2026 — Seidenberg School of CSIS, Pace University*

*A gentle introduction, before the Networked Tic-Tac-Toe project*

## How to use this tutorial

This tutorial teaches network programming with the smallest program that is
still useful. A **client** sends the radius of a circle, and a **server**
replies with its area. The arithmetic is one line. Everything else in these
programs is networking, and that is the point: with almost nothing else to
read, you can see clearly what the network part does.

Every program exists in **Python and in Java**, and they work together: a
Java client can talk to a Python server and the other way round.

* **If you know only Python**, read the Python code and skip the Java. Each
  Java listing sits next to the Python version that does the same thing, so
  it is there when you are curious. You never need Java for the exercises.
* **If you know Python and Java**, compare the two columns. The networking
  is the same in both, because both call the operating system's sockets.

You need Python 3.8 or newer. For the Java programs you also need a JDK 17
or newer. There is nothing else to install. All the files are in the
`areaServer` folder:

| File | What it is |
|---|---|
| `step1_server.py`, `step1_client.py` | The smallest possible server and client: one request, then exit |
| `area_server.py`, `area_client.py` | The real server (many clients at once, options for every connection method) and client |
| `java/src/` | The same four programs in Java: `Step1Server`, `Step1Client`, `AreaServer`, `AreaClient` |
| `original/` | The first versions, in Python and Java, kept so you can find their bugs (section 10) |
| `tests/run_tests.py` | 70 automatic checks, including every Python/Java pairing |

Each section ends with a **Try it** box. Do them: networking makes sense
much faster when you watch it happen than when you read about it. To see a
whole lab run first, watch `docs/lab-run.mp4` (5 minutes): it runs step 1,
the real server, and then the walkthrough from section 8 on two lab PCs.

On macOS and Linux, type `python3` where this tutorial says `python`.

## 1. Run it first

Open **two** terminal windows in the `areaServer` folder.

Terminal 1, the server:

```bash
python area_server.py
```

Terminal 2, the client:

```bash
python area_client.py
```

Type a few radii, such as `1`, `2.5` and `hello`, then `q` to quit. Watch
both windows. The server prints a line for every connection and every
request:

```
21:47:50 [client-1] connected 127.0.0.1:55844   (threads running: 2)
21:47:50 [client-1] 127.0.0.1:55844 sent '2.5' -> 19.634954084936208
21:47:50 [client-1] 127.0.0.1:55844 sent 'hello' -> ERROR radius must be a number
21:47:51 [client-1] disconnected 127.0.0.1:55844 after 2 request(s)
```

You have just used a network. The two programs did not share any variables
or call each other's functions. They exchanged **bytes** through the
operating system, exactly as a browser and a web server do.

**The Java versions.** Compile them once, then run them from the same
folder. They accept exactly the same options as the Python programs:

```bash
javac -d java/out java/src/*.java
java -cp java/out AreaServer
java -cp java/out AreaClient
```

(On Windows, `java\build.bat` does the compiling.) Any server works with any
client: start the Java server and connect the Python client, or the other
way round. Nothing in either program knows or cares which language is on
the other end. They only agree on the messages (section 5).

> **Try it.** Open a third terminal and start a second client while the
> first is still running, this time in the other language. Both are served.
> In the server's log, notice that the two clients have different numbers
> after the colon (`55844`, `55850`...). Section 6 explains those numbers.

**Running on different lab PCs?** Once it works on one PC, section 8,
"Running the server and clients on different lab PCs", shows how to run the
server on one lab PC and clients on others, step by step.

## 2. The big idea: addresses and ports

To reach a program on another computer you need two numbers.

* An **IP address** names a computer (strictly, one of its network
  connections). `192.168.1.23` is a typical home or campus address.
* A **port** names one program on that computer. It is a number from 0
  to 65535. Our server uses port `8000`.

A good comparison is a building and an apartment. The IP address is the
street address of the building. The port is the apartment number. A letter
needs both to arrive.

Some addresses are special:

| Address | Meaning |
|---|---|
| `127.0.0.1` (or the name `localhost`) | "This computer." Traffic never leaves the machine. Perfect for testing with two terminals. |
| `0.0.0.0` | Used only by servers: "listen on every network this computer is connected to." |
| `192.168.x.x`, `10.x.x.x`, `172.16.x.x`–`172.31.x.x` | Private addresses, used inside a home, campus or company network |
| `::1` | "This computer" in IPv6, the newer, longer address format |

Ports below 1024 (web servers use 80 and 443) are reserved for well-known
services. Use 1024 to 65535 for your own programs. Only one program at a
time can listen on a given port.

> **Try it.** Find your computer's IP address. On Windows run `ipconfig` and
> look for "IPv4 Address". On macOS run `ipconfig getifaddr en0`. On Linux
> run `ip addr`. The area server also prints it when it starts: look for the
> line "from other computers".

## 3. A socket is a phone line for programs

Sending data across a network is complicated: data is cut into packets,
which can be lost, duplicated or reordered. The operating system handles all
of that, and gives your program a simple object to use instead: a
**socket**.

A socket is one end of a connection. You write bytes into your end, and they
come out of the other end, in order, without gaps. Behind the scenes, the
**TCP** protocol does the hard work: numbering packets, resending lost ones
and putting them back in order.

A phone call is a good model of the steps. Python names each step; Java
combines some of them into one constructor:

| Phone call | Python server | Python client | Java |
|---|---|---|---|
| Get a phone | `socket()` | `socket()` | |
| Get a phone number | `bind((host, port))` | (the OS picks one) | server: `new ServerSocket(port)` does all three |
| Turn the ringer on | `listen()` | | |
| Dial | | `connect((host, port))` | client: `new Socket(host, port)` |
| Pick up when it rings | `accept()` | | `accept()` |
| Talk and listen | `sendall()` / `recv()` | `sendall()` / `recv()` | `getOutputStream()` / `getInputStream()` |
| Hang up | `close()` | `close()` | `close()` |

The same steps as a picture, in time order from top to bottom:

```
        SERVER                                  CLIENT
   socket()
   bind(("127.0.0.1", 8000))
   listen()
   accept()  ... waits ...                 socket()
        <------------ connection -------------  connect(("127.0.0.1", 8000))
   accept() returns a NEW socket
   recv()    ... waits ...
        <------------- b"2.5\n" --------------  sendall(b"2.5\n")
   sendall(b"19.63...\n")  ------------------>  recv()
   close()                                      close()
```

These are the same operations in every language. Java, C and JavaScript all
use the operating system's socket interface underneath, so what you learn
here carries over.

## 4. Step 1: the smallest server and client

Here is the core of the server, `step1_server.py`, next to the Java version,
`Step1Server.java`. The numbers mark the six steps:

```python
server = socket.socket(socket.AF_INET,     # 1
                       socket.SOCK_STREAM)
server.bind(("127.0.0.1", 8000))           # 2
server.listen()                            # 3

conn, addr = server.accept()               # 4
print("Client connected from", addr)

data = conn.recv(1024)                     # 5
radius = float(data.decode().strip())
area = math.pi * radius * radius
conn.sendall(f"{area}\n".encode())

conn.close()                               # 6
server.close()
```

```java
ServerSocket server = new ServerSocket(  // 1-3
    8000, 50, InetAddress.getByName("127.0.0.1"));

Socket conn = server.accept();           // 4
System.out.println("Client: "
    + conn.getRemoteSocketAddress());

BufferedReader in = new BufferedReader(  // 5
    new InputStreamReader(conn.getInputStream(), UTF_8));
OutputStream out = conn.getOutputStream();
double radius = Double.parseDouble(in.readLine().trim());
double area = Math.PI * radius * radius;
out.write((area + "\n").getBytes(UTF_8));

conn.close();                            // 6
server.close();
```

And the client, `step1_client.py` and `Step1Client.java`:

```python
radius = input("Radius: ")
client = socket.socket(socket.AF_INET,
                       socket.SOCK_STREAM)
client.connect(("127.0.0.1", 8000))
client.sendall(f"{radius}\n".encode())
reply = client.recv(1024)
print("Area from server:",
      reply.decode().strip())
client.close()
```

```java
String radius = new Scanner(System.in).nextLine();
Socket client = new Socket("127.0.0.1", 8000);
OutputStream out = client.getOutputStream();
out.write((radius + "\n").getBytes(UTF_8));
BufferedReader in = new BufferedReader(
    new InputStreamReader(client.getInputStream(), UTF_8));
System.out.println("Area from server: " + in.readLine());
client.close();
```

Line by line (the Python names; Java does the same with different names):

1. `socket.socket(AF_INET, SOCK_STREAM)` creates a socket. `AF_INET` means
   IPv4 addresses. `SOCK_STREAM` means TCP: a reliable stream of bytes.
2. `bind(("127.0.0.1", 8000))` claims port 8000 on this computer. The
   address is a **tuple**, so there are two pairs of parentheses.
3. `listen()` tells the OS to start accepting connections for us. In Java,
   the `ServerSocket` constructor does steps 1 to 3 at once.
4. `accept()` **blocks** (waits) until a client connects. It then returns a
   *new* socket, `conn`, for talking to that one client. The original
   socket, `server`, keeps listening for others. Java has two classes for
   these two roles: `ServerSocket` waits, `Socket` talks.
5. `recv(1024)` waits for data and returns up to 1024 **bytes**. Networks
   carry bytes, not strings or numbers, so we convert: `.decode()` turns
   bytes into a string, and `.encode()` turns a string into bytes. Java's
   `getBytes()` and `InputStreamReader` do the same jobs. (In the listings,
   `UTF_8` is short for `StandardCharsets.UTF_8`.)
6. `close()` hangs up and frees the port.

> **Try it.** Run `python step1_server.py`, then `python step1_client.py` in
> a second terminal. Then try three experiments, one at a time. First, run
> the client when no server is running, and read the error: *connection
> refused* means nobody is listening on that port. Second, start two copies
> of the server: the second fails with *address already in use*, because
> only one program can listen on a port. Third, type `hello` as the radius:
> the server crashes with `ValueError` (Java: `NumberFormatException`). A
> real server must never trust what clients send (section 9).

## 5. A tiny protocol: one line each way

Two programs can only understand each other if they agree on the rules: who
speaks first, what a message looks like, and how the other side knows a
message is complete. Those rules are a **protocol**. Ours is very small:

* The client sends a radius as text, ending in a newline: `2.5\n`.
* The server replies with the area, or with an error, also ending in a
  newline: `19.634954084936208\n` or `ERROR radius must be a number\n`.
* The client may send many radii on one connection. `quit` or closing the
  connection ends the session. Blank lines are ignored.

The protocol is the *only* thing the Python and Java programs share. That is
why they can be mixed. (One small difference shows up only for very large or
very small areas: Python prints `3.14e+20`, Java prints `3.14E20`. Both are
valid numbers, and both languages can read either form.)

**Why the newline?** TCP delivers a *stream* of bytes, not separate
messages. If a client sends `1\n` and then `2\n`, one `recv()` on the server
might return `b"1\n2\n"` (both at once), or only `b"1"` (part of one). On
your own computer this rarely happens, so the step 1 programs seem fine. On
a real network it happens all the time. The newline marks where each message
ends, so the receiver can collect bytes until it sees one.

Both languages can do that collecting for you. Python's `makefile()` and
Java's `BufferedReader` wrap a socket so that reading returns exactly one
line, however the bytes arrived. This is the heart of both real servers:

```python
with conn, conn.makefile("r", encoding="utf-8") as reader:
    while True:
        line = reader.readline(1024)
        if line == "":             # the client hung up
            break
        reply = compute_reply(line.strip())
        conn.sendall(f"{reply}\n".encode("utf-8"))
```

```java
try (conn) {   // closes the socket however we leave
    BufferedReader in = new BufferedReader(new
        InputStreamReader(conn.getInputStream(), UTF_8));
    OutputStream out = conn.getOutputStream();
    while (true) {
        String line = in.readLine();
        if (line == null) break;   // the client hung up
        String reply = computeReply(line.trim());
        out.write((reply + "\n").getBytes(UTF_8));
    }
}
```

Note the different "hung up" signals: Python's `readline()` returns an empty
string, Java's `readLine()` returns `null`. Forgetting to check for it is one
of the bugs in the original Java version (section 10).

Because the protocol is plain text, you can type it yourself. Any tool that
opens a TCP connection and sends what you type will do:

```bash
python ../python/raw_client.py --port 8000
```

(`raw_client.py` comes with the tic-tac-toe project, one folder up.) On macOS
and Linux, `nc 127.0.0.1 8000` works too. `nc` (netcat) is a small tool that
connects to a port and sends whatever you type.

> **Try it.** With either server running, connect with `raw_client.py`.
> Type `3`, then `abc`, then `-1`, then `1e3`, then `quit`. You are speaking
> the protocol by hand, with no client program in between.

## 6. Serving many clients with threads

### The problem: one client at a time

Start the server so that every answer takes 5 seconds, and so that it
handles only one client at a time:

```bash
python area_server.py --mode single --delay 5
```

Now start two clients in two terminals and send a radius from each at the
same time. The second client waits until the first one is completely
finished, *including the time the first user spends typing*. One slow user
blocks everyone else.

The reason is the shape of the program. In single mode the server's only
thread does this:

```python
while True:
    conn, addr = listener.accept()   # wait
    handle_client(conn, addr, args)  # serve it all
```

```java
while (true) {
    Socket conn = listener.accept();   // wait
    handleClient(conn);                // serve it all
}
```

While `handle_client` is running, nobody calls `accept()`. New clients can
still connect: the operating system completes their connection and keeps
it in a queue (the **backlog**). But no code reads from them.

### The fix: a new thread for every client

A **thread** is a separate line of execution inside the same program. Each
thread runs its own code at the same time as the others. The server's main
thread only accepts connections, and it starts one new thread to serve each
client:

```python
while True:
    conn, addr = listener.accept()
    threading.Thread(target=handle_client,
                     args=(conn, addr, args),
                     daemon=True).start()
    # back to accept() at once
```

```java
while (true) {
    Socket conn = listener.accept();
    Thread t = new Thread(() -> handleClient(conn));
    t.setDaemon(true);
    t.start();
    // back to accept() at once
}
```

This is called **thread per connection**. It is the default mode of both
servers, and it is the same design the tic-tac-toe servers use. In Java,
`() -> handleClient(conn)` is a *lambda*: a small function with no name,
like Python's `lambda: handle_client(conn)`.

```
                  listener (port 8000)
   main thread:   accept() -> start thread -> accept() -> start thread -> ...
                                 |                          |
   client-1 thread:   handle_client(conn1): read, reply, read, reply, ...
   client-2 thread:                           handle_client(conn2): ...
```

A **daemon** thread does not keep the program alive by itself, so Ctrl+C
stops the whole server even while clients are connected.

### How does one port serve many clients?

Every client connects to port 8000, so how does the server keep their bytes
apart? The operating system identifies each connection by **four** numbers:

```
(client IP, client port, server IP, server port)
(127.0.0.1, 55844,       127.0.0.1, 8000)   <- client 1
(127.0.0.1, 55850,       127.0.0.1, 8000)   <- client 2
```

The client's port is chosen by its operating system (an **ephemeral** port),
and it is different for every connection. That is the second number in the
server's log. Each `accept()` returns a socket bound to one of these
four-number combinations.

> **Try it.** Run `python area_server.py --delay 5` (thread mode, the
> default). Start three clients and send a radius from each within a few
> seconds. Each answer arrives about 5 seconds after its request, not after
> 5, 10 and 15 seconds. Now try `--mode single` again and compare. Watch
> the `threads running:` count in the server log as clients come and go.

## 7. Limiting the number of clients

A thread costs memory. If 10,000 clients connect, a thread-per-connection
server starts 10,000 threads, and the computer may run out of memory. A
careful server sets a limit:

```bash
python area_server.py --mode limited --max-clients 3
```

The limit is enforced with a **semaphore**, a counter shared by all threads.
`acquire()` takes one of the free slots, or waits until one is free.
`release()` gives a slot back:

```python
slots = threading.Semaphore(3)

while True:
    slots.acquire()          # wait for a slot
    conn, addr = listener.accept()
    threading.Thread(target=serve_then_release,
        args=(conn, addr, args, slots)).start()

def serve_then_release(conn, addr, args, slots):
    try:
        handle_client(conn, addr, args)
    finally:
        slots.release()      # always give it back
```

```java
Semaphore slots = new Semaphore(3);

while (true) {
    slots.acquire();         // wait for a slot
    Socket conn = listener.accept();
    new Thread(() -> {
        try {
            handleClient(conn);
        } finally {
            slots.release(); // always give it back
        }
    }).start();
}
```

The `finally` matters. If a client crashes and `handle_client` raises an
exception, the slot is still returned. Without it, every crash would use up
a slot forever, and the server would eventually stop serving anyone. (The
real `area_server.py` calls `acquire(timeout=1.0)` in a loop instead, so that
Ctrl+C still works on Windows.)

Two other common designs, for later:

* **A thread pool** (Python's `ThreadPoolExecutor`, Java's
  `Executors.newFixedThreadPool`) keeps a fixed set of threads and hands
  each new connection to a free one.
* **asyncio** (Python) and **NIO selectors** (Java) serve thousands of
  clients with a single thread, by switching between them whenever one would
  have to wait. The tic-tac-toe tutorial shows an example.

> **Try it.** Start `python area_server.py --mode limited --max-clients 2
> --delay 3`. Connect three clients. The third one connects (the OS accepts
> it into the backlog) but gets no answer until one of the first two quits.

## 8. Connection methods, and running on lab PCs

The same programs can connect in several ways. Each row shows the Python
commands. For Java, write `java -cp java/out AreaServer` instead of
`python area_server.py`, and `java -cp java/out AreaClient` instead of
`python area_client.py`; the options are the same.

| Situation | Server | Client |
|---|---|---|
| Both on one computer (testing) | `python area_server.py` | `python area_client.py` (default `--host 127.0.0.1`) |
| Server must not be reachable from other computers | `python area_server.py --host 127.0.0.1` | `python area_client.py` |
| Client on another computer on the same network | `python area_server.py` (default `--host 0.0.0.0`) | `python area_client.py --host 192.168.1.23` (the server's IP) |
| Port 8000 already in use | `python area_server.py --port 9000` | `python area_client.py --port 9000` |
| IPv6 | `python area_server.py --ipv6` | `python area_client.py --host ::1` (or the server's IPv6 address) |
| One connection per request | any | `python area_client.py --mode per-request` |
| Using a host name instead of an IP | any | `python area_client.py --host my-laptop.local` (if the network can resolve the name) |
| Mixing languages | `java -cp java/out AreaServer` | `python area_client.py` (or the other way round) |

### The bind address decides who can connect

The server's `--host` is the address it **binds** to:

* `127.0.0.1` accepts connections from this computer only. This is the safe
  choice while you develop, because nobody else can reach your server.
* `0.0.0.0` accepts connections on every network the computer is
  connected to: Wi-Fi, Ethernet, and itself. Use it when classmates must
  connect to you.

A very common surprise: "it works on my laptop but my partner cannot
connect." The usual cause is a server bound to `127.0.0.1`.

### One connection, or one per request?

Both clients can use a connection in two ways:

* **session** (the default): connect once, send many radii, say `quit`.
  The original Java client worked this way.
* **per-request**: connect, send one radius, read the answer, hang up, and
  connect again for the next radius. The original Python client worked this
  way.

Run `python area_client.py --mode per-request --radius 1 2 3` and look at the
`[connected: ...]` lines: every request comes from a new client port,
because every request is a new connection. Each connection costs an extra
round trip for the TCP handshake before any data moves. Early web browsers
opened a new connection for every image, which made pages slow. HTTP/1.1
switched to keeping connections open, like our session mode.

### Firewalls and campus networks

A **firewall** decides which connections may reach a computer. The first time
your server listens, Windows may ask whether to allow Python (or Java).
Allow it for the kind of network you are on. Windows treats most new Wi-Fi
networks as **Public**, so on campus Wi-Fi the Public box usually matters,
not only Private. If a classmate still cannot connect:

1. Check that the server says `listening on 0.0.0.0`, not `127.0.0.1`.
2. Check that the client uses the server's LAN IP address and the same port.
3. Check that both computers are on the same network. Guest and campus
   Wi-Fi often block connections between devices ("client isolation"). A
   phone hotspot is a quick workaround.

### Running the server and clients on different lab PCs

This is the real thing: the server runs on one lab PC, and clients on other
lab PCs connect to it across the lab network. The video `docs/lab-run.mp4`
shows every step. The examples use `10.20.31.44` for the server PC; use the
address your own server prints.

```
                     lab network
   Lab PC 1 (server)  <------------  Lab PC 2 (client)  10.20.31.52
   10.20.31.44        <------------  Lab PC 3 (client)  10.20.31.53
   port 8000          <------------  Lab PC 4 (client)  10.20.31.54
```

The commands for each role. Python and Java can be mixed freely: a Java
client works with the Python server, and the other way round.

| Role | Python | Java (run `java\build.bat` once first) |
|---|---|---|
| Server PC (one) | `python area_server.py` | `java -cp java/out AreaServer` |
| Each client PC | `python area_client.py --host 10.20.31.44` | `java -cp java/out AreaClient --host 10.20.31.44` |
| Test the path (client PC) | `Test-NetConnection 10.20.31.44 -Port 8000` in PowerShell | (same) |

**In the Pace lab classroom**, Pace ITS has set up the lab PCs so that
client/server programs can connect across them. You do not need to change
any firewall settings there (and lab PCs do not let students change them).
If a connection between two lab PCs still fails at step 5, tell your
instructor instead of trying to change settings.

Follow these steps in order. If something fails, you then know which step
failed, and so what to fix.

1. **Set up every PC.** On each lab PC you use, unzip the student zip file
   and open a Command Prompt in the `areaServer` folder (in File Explorer,
   type `cmd` in the address bar). If that PC will run Java, run
   `java\build.bat` once.
2. **Start the server on the server PC** with no options, so it listens on
   every network, on port 8000: `python area_server.py` (or
   `java -cp java/out AreaServer`). Leave this window open. (On your own
   laptop, answer the firewall prompt if Windows shows one: allow access,
   for your network type; see "Firewalls" above.)
3. **Read the server's address.** The server prints a line such as
   `from other computers: python area_client.py --host 10.20.31.44 --port 8000`.
   Write the address on the board, or send it to your partner.
4. **Test on the server PC itself.** In a second Command Prompt on the
   server PC, run `python area_client.py --host 10.20.31.44 --radius 1`,
   with the server's own network address. If `python area_client.py
   --radius 1` works but this does not, the server is not listening on the
   network: did you start it with `--host 127.0.0.1`?
5. **Test the path from a client PC**, before running the client. This
   checks the network without any of our code:

```
Test-NetConnection 10.20.31.44 -Port 8000    # Windows PowerShell
nc -vz 10.20.31.44 8000                      # macOS / Linux
```

   Success shows `TcpTestSucceeded : True` (Windows) or `succeeded`
   (`nc`). The server logs a connection with 0 requests: that was the test.
   Do not rely on `ping`. Windows blocks ping by default, so ping can fail
   even when the area server is perfectly reachable.
6. **Connect from the client PC.** Run `python area_client.py --host
   10.20.31.44` (or `java -cp java/out AreaClient --host 10.20.31.44`) and
   type radii. The client prints both ends of the connection, for example
   `[connected: this client is 10.20.31.52 port 51203, the server is
   10.20.31.44 port 8000]`, and the server's log shows the *client PC's*
   address instead of `127.0.0.1`: your bytes crossed the network.
7. **Add more client PCs.** Every other client PC runs the same command,
   with the same `--host`. Each one gets its own thread on the server: watch
   `threads running:` climb in the server's log as they connect. To see the
   difference threads make, restart the server with `--delay 3`, ask three
   client PCs to send a radius at the same moment, and compare with
   `--mode single --delay 3` (section 6).

**If a step fails**, the client's error message tells you where to look:

| What the client says | Most likely cause | What to do |
|---|---|---|
| "No server is listening on ..." (connection refused) | The server PC answered, but nothing listens on that port: server stopped, wrong `--port`, or bound to `127.0.0.1` | Check the server window, the port, and step 4 |
| "No answer ... within 10 s" (timeout) | Nothing answered at all: wrong IP address, the server PC's firewall dropped the connection, or the Wi-Fi isolates devices | Check the address; redo step 5; check the firewall; try a phone hotspot |
| Step 4 works, step 5 fails | The network or firewall between the PCs | Firewall settings (below), or a different network |
| "Unknown host name" | A typo in a host name | Use the IP address the server printed |

Refused and timed out mean different things. *Refused* means a computer
answered "nobody here", so the address is right and the problem is the
server. *Timed out* means no answer at all, so look at the address, the
firewall and the network.

**If the firewall prompt was missed or answered "Cancel"**, Windows
remembers that answer and silently drops connections from other PCs (a
timeout). To change it: Windows Security, Firewall & network protection,
"Allow an app through firewall", Change settings, then tick Private and
Public for "Python" (for Java, an entry such as "OpenJDK Platform binary").
This needs administrator rights. `Get-NetConnectionProfile` in PowerShell
shows whether Windows considers your network Public or Private. You need
this on your own laptop, not in the Pace lab.

**Several groups in one room.** Every server PC has its own IP address, so
all groups can use port 8000 at the same time without clashing; each client
picks its group's server with `--host`. Two servers need different ports
only when they run on the *same* PC.

**The whole class, one server.** The instructor runs the server at the front
of the room, projects its log, and writes its address on the board. Every
student connects with `--host`. With `--delay 2`, the class can watch
`threads running:` climb as they join. Restarting the server with
`--mode single`, or `--mode limited --max-clients 5`, lets everyone feel the
queue from sections 6 and 7 on their own screen.

> **Try it.** Pair up with a classmate. One runs the server, the other
> connects with `--host`, using the other language. Then restart the server
> with `--host 127.0.0.1` and try again: the connection is refused, or
> times out.

## 9. When things go wrong

On a network, failures are normal: servers are not running, Wi-Fi drops,
users type nonsense. Good network programs expect this.

| What happened | Python raises | Java throws | What our programs do |
|---|---|---|---|
| No server on that address and port | `ConnectionRefusedError` | `ConnectException` | Client: "No server is listening on ..." |
| Wrong host name | `socket.gaierror` | `UnknownHostException` | Client: "Unknown host name ..." |
| No answer (wrong IP, firewall) | `socket.timeout` | `SocketTimeoutException` | Client gives up after `--timeout` seconds (default 10) |
| Port already used by another server | `OSError` | `BindException` | Server: "Cannot listen ... Try --port 9000" |
| The other side's program crashed | `ConnectionResetError` | `SocketException` | Server logs it; that thread ends; other clients carry on |
| A client sends `hello`, `-2` or `nan` | (our own check) | (our own check) | Server replies `ERROR ...` and keeps the connection |
| A client connects and says nothing | `socket.timeout` | `SocketTimeoutException` | Server disconnects it after `--idle-timeout` seconds (default 300) |

Two rules are worth remembering:

* **Never trust input from the network.** The server checks every radius:
  it must be a number, it must not be negative, and it must not be `nan` or
  `inf`. A bad request gets an error reply, never a crash. Check this in
  `compute_reply()` (Java: `computeReply()`). The Java version checks the
  text with a regular expression first, because Java's `parseDouble` also
  accepts forms such as `1d` that Python rejects: both servers must answer
  the same request the same way.
* **Never wait forever.** Without a timeout, a thread blocked in `recv()`
  waits for a silent client forever, and each such client ties up one
  thread. Python's `conn.settimeout(...)` and Java's `setSoTimeout(...)` put
  a limit on every wait.

## 10. What was wrong with the first versions?

The folder `original/` holds the first versions of this program, in Python
and Java. They look reasonable, and they work for a quick demo. Read them
before this section and try to find problems. Each problem below is a common
mistake in real network code. The main ones were confirmed by running the
original programs.

**The Python version** (`AreaServer.py`, `AreaClient.py`):

| Problem | What you see | How the new programs fix it |
|---|---|---|
| `time` is used but never imported | When the thread limit is reached, the server crashes with `NameError` | Not needed: the semaphore waits instead |
| `active_threads` goes up but never goes down | The limit is reached after the 10th client *ever*, even if all 10 have left. With `time` imported, the server would then wait forever | A semaphore slot is released in `finally` when each client leaves |
| The thread limit is checked in the accept loop with `sleep(1)` | Busy-waiting: the loop wakes up every second to check | `acquire()` waits until a slot is free |
| A client hanging up is read as `""`, then `float("")` fails | Every normal disconnect is logged as "sent invalid value" | `readline()` returning `""` is treated as "the client left" |
| A bad request closes the connection without a reply | The client gets no explanation, only a closed connection | The server replies `ERROR ...` and keeps the connection open |
| No timeouts | A silent client holds a thread forever | `--idle-timeout`, and the client's `--timeout` |
| `client.recv(1024)` assumes one call gets one whole reply | Can fail on a real network with a partial reply | `makefile()` and `readline()` |
| One new connection per radius | Extra handshake per request | Session mode by default; per-request kept as an option |
| `host` and `port` are fixed in the code | To use another computer, you edit the source | `--host` and `--port` options |

**The Java version** (`AreaServer.java`, `AreaClient.java`):

| Problem | What you see | How the new programs fix it |
|---|---|---|
| `readLine()` returns `null` when the client hangs up, and `new StringTokenizer(null)` throws | A `NullPointerException` stack trace for every normal disconnect | Check `line == null` first |
| A blank line makes `st.nextToken()` throw | The thread dies with a stack trace | Blank lines are ignored |
| On bad input the thread returns without closing the socket | The client waits forever for a reply; the socket leaks | `try (conn)` always closes it; the server replies `ERROR ...` |
| `println()` ends lines with the platform's line ending | Replies end in `\r\n` on Windows but `\n` elsewhere | Write `"\n"` explicitly |
| No character set given to the readers and writers | The encoding depends on the computer's settings | `UTF_8` everywhere |
| The limit polls `ThreadGroup.activeCount()` with `sleep(1000)` | Busy-waiting, and `activeCount()` is only an estimate | A `Semaphore` |
| `class Server extends Thread`, then wrapped in another `Thread` | Two thread objects per client: confusing | A lambda passed to one `Thread` |
| No timeouts | A silent client holds a thread forever | `setSoTimeout()` on both sides |
| The client reads radii with a `JOptionPane` dialog | Needs a desktop; cannot be scripted or tested | Console input, or `--radius 1 2 3` |

The lesson in the first rows is also a networking lesson: code that runs
only in rare situations (the 10th client, a hang-up, a crash, a timeout) is
exactly where bugs hide. That is why `tests/run_tests.py` connects many
clients, kills one in the middle of a session, and sends bad input on
purpose.

## 11. Testing a network program

Run the automatic tests from the `areaServer` folder:

```bash
python tests/run_tests.py
```

The script compiles the Java code, starts real servers (Python on ports 8701
to 8707, Java on 8801 to 8807), connects to them with both real clients and
with raw sockets, and checks 70 things, including:

* every server/client pairing: Python and Java, in all four combinations;
* every bad input gets the same `ERROR` reply from both servers;
* two requests sent in one packet, and one request split across two packets,
  are both handled correctly (the framing problem from section 5);
* a server bound to `127.0.0.1` cannot be reached through the LAN address;
* three clients that each need 1 second are served in about 1 second
  (thread mode), 3 seconds (single mode) and 2 seconds (limited to 2).

Expected last line: `70/70 checks passed.` (`-v` shows the servers' logs.)

## 12. Lab exercises

Start with the first three. Each can be done in Python or in Java.

1. **Change the port, mix the languages.** Run a server and a client on port
   9000, one in each language. Then ask a classmate to connect to your
   server from their computer.
2. **A second calculation.** Add a request `square 3` that returns the area
   of a square with side 3. Keep plain radii working. Which file changes:
   the client, the server, or both? (Hint: think about who checks the
   input.) If you change only one server, what does a client see when it
   talks to the other one?
3. **Count requests.** Make the server reply to `stats` with the number of
   requests it has answered from *all* clients. Several threads now update
   one counter. Protect it with a lock (`threading.Lock()` in Python,
   `synchronized` or `AtomicInteger` in Java) and explain what could go
   wrong without it.
4. **A welcome message.** Make the server send `HELLO area-server 1` as soon
   as a client connects. Update the client to read and print it. Now the
   server speaks first: what happens when an *old* client meets the *new*
   server?
5. **Measure the cost of a connection.** Time
   `--mode per-request --radius` with 200 radii, then `--mode session` with
   the same 200 radii. Which is faster, and by how much? Try it again
   across the network with a classmate.
6. **Find the limit.** Start the server with `--mode limited --max-clients 2
   --delay 10`. How many clients can connect before one of them waits?
   Where are the waiting clients (hint: `listen()` and the backlog)?
7. **A third language.** Write a client in JavaScript, C or C# that speaks
   this protocol. If it works with both servers unchanged, you have proved
   once more that the protocol, not the language, is what matters.
8. **UDP version (challenge).** Write a UDP server and client: in Python with
   `SOCK_DGRAM`, `sendto()` and `recvfrom()`, or in Java with
   `DatagramSocket` and `DatagramPacket`. There is no `listen()`, no
   `accept()` and no connection. What happens if the server is not running?
   (Compare with TCP's "connection refused".)

## 13. Review questions

1. What two numbers does a client need in order to reach a server program?
2. Why does `accept()` return a new socket, instead of the server reading
   from its listening socket?
3. A server works when the client runs on the same computer, but a
   classmate cannot connect. Give three possible causes.
4. Why do our messages end with a newline? What can go wrong with
   `recv(1024)` without one?
5. Why does a single-threaded server make every client wait for the slowest
   user?
6. Many clients connect to port 8000 at the same time. How does the
   operating system keep their data apart?
7. Why must the semaphore slot be released in a `finally` block?
8. What is the difference between binding to `127.0.0.1` and to `0.0.0.0`?
9. Why should a server never crash on bad input from a client?
10. A Python client talks to a Java server. What do the two programs share?

<details><summary>Answers</summary>

1. The server's IP address (or a host name that resolves to it) and its port
   number.
2. The listening socket only receives new connections; each client needs
   its own socket so the server can keep listening while it talks.
3. Bound to `127.0.0.1`; a firewall; different networks or Wi-Fi client
   isolation (or simply a wrong IP address or port).
4. TCP is a stream of bytes with no message boundaries. One `recv()` may
   return half a message or two messages. The newline tells the receiver
   where each message ends.
5. While its only thread serves one client, nobody calls `accept()` or reads
   from other clients. Time the first user spends typing is time everyone
   else waits.
6. Each connection is identified by four numbers: client IP, client port,
   server IP, server port. Each client has a different (ephemeral) client
   port, so the four numbers are different for every connection.
7. If `handle_client` raises an exception (for example the client's
   connection is reset), code after it never runs. `finally` runs anyway, so
   the slot is always given back.
8. `127.0.0.1` accepts connections only from the same computer. `0.0.0.0`
   accepts them on every network interface, so other computers can connect.
9. One bad client would stop the service for every other client. Anyone on
   the network can send anything, by mistake or on purpose.
10. Only the protocol: one line of UTF-8 text each way. No code, no
    variables, no language.

</details>

## 14. Next: the Networked Tic-Tac-Toe project

You now know the core of network programming. The tic-tac-toe project in the
folder above uses every idea from this tutorial, and adds the ones a real
multiplayer application needs:

| In the area server | In tic-tac-toe |
|---|---|
| One line of text per message | One line of **JSON** per message, with a `type` field |
| Each client works alone | Two clients are **paired** into a game |
| Threads never share data | Threads share games, so they need **locks** |
| Client finds the server with `--host` | Clients can also find servers by **UDP broadcast** |
| Python and Java, one protocol | The same, but Java needs its own JSON reader |
| `ERROR ...` replies | Errors, plus a player who leaves mid-game |

Start with its README and `docs/tutorial.md` (sections 7 and 9 will look familiar).
