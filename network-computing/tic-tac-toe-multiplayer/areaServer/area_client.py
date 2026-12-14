"""Area client: sends radii to area_server.py and prints the areas it gets back.

    python area_client.py                          # type radii; server on this computer
    python area_client.py --host 192.168.1.23      # server on another computer
    python area_client.py --host ::1               # this computer, over IPv6
    python area_client.py --radius 1 2.5 10        # send these radii, then exit
    python area_client.py --mode per-request       # a NEW connection for every radius

Two ways to use a connection:
    session      connect once, send many requests, then say "quit" (the default)
    per-request  connect, send one request, read one reply, close; repeat
"""

import argparse
import socket
import sys


def typed_radii():
    """Yield what the user types, until they type q or press Ctrl+Z/Ctrl+D."""
    while True:
        try:
            text = input("Radius (q to quit): ").strip()
        except EOFError:
            return
        if text.lower() in ("q", "quit"):
            return
        if text:
            yield text


def connect(host, port, timeout):
    """socket() + connect(). create_connection also looks up host names and IPv6."""
    sock = socket.create_connection((host, port), timeout=timeout)
    me, server = sock.getsockname(), sock.getpeername()
    print(f"[connected: this client is {me[0]} port {me[1]}, "
          f"the server is {server[0]} port {server[1]}]")
    return sock


def ask(sock, reader, radius):
    """Send one request line and read one reply line."""
    sock.sendall(f"{radius}\n".encode("utf-8"))
    reply = reader.readline().strip()
    if reply == "":
        raise ConnectionError("the server closed the connection")
    if reply.startswith("ERROR"):
        print(f"radius {radius!r}: server says {reply}")
    else:
        print(f"radius {radius} -> area {reply}")
    return reply


def run_session(args, radii):
    """One connection for all requests."""
    with connect(args.host, args.port, args.timeout) as sock, \
            sock.makefile("r", encoding="utf-8") as reader:
        for radius in radii:
            ask(sock, reader, radius)
        sock.sendall(b"quit\n")                # polite goodbye; closing would also do


def run_per_request(args, radii):
    """A new connection (with a new client port) for every request."""
    for radius in radii:
        with connect(args.host, args.port, args.timeout) as sock, \
                sock.makefile("r", encoding="utf-8") as reader:
            ask(sock, reader, radius)


def main():
    parser = argparse.ArgumentParser(description="Area client")
    parser.add_argument("--host", default="127.0.0.1",
                        help="server name or IP address (default 127.0.0.1 = this computer)")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--mode", choices=["session", "per-request"], default="session")
    parser.add_argument("--radius", nargs="+", metavar="R",
                        help="radii to send without asking (for scripts and tests)")
    parser.add_argument("--timeout", type=float, default=10,
                        help="seconds to wait for the server before giving up")
    args = parser.parse_args()

    radii = args.radius if args.radius else typed_radii()
    run = run_session if args.mode == "session" else run_per_request
    where = f"{args.host} port {args.port}"
    try:
        run(args, radii)
    except ConnectionRefusedError:
        sys.exit(f"No server is listening on {where}. Is it running? Right --host and --port?")
    except socket.gaierror:
        sys.exit(f"Unknown host name {args.host!r}.")
    except socket.timeout:
        sys.exit(f"No answer from {where} within {args.timeout:g} s "
                 "(wrong address, a firewall, or a busy server).")
    except OSError as e:          # includes ConnectionError (reset, closed)
        sys.exit(f"Network error talking to {where}: {e}")
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
