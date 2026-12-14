"""Area server: a first multi-client TCP server (Python standard library only).

    python area_server.py                          # all networks, port 8000, a thread per client
    python area_server.py --host 127.0.0.1         # this computer only
    python area_server.py --port 9000              # a different port
    python area_server.py --mode single            # one client at a time (see why threads matter)
    python area_server.py --mode limited --max-clients 3   # at most 3 clients served at once
    python area_server.py --delay 3                # pretend every answer takes 3 seconds
    python area_server.py --ipv6                   # accept IPv6 and IPv4 clients

Protocol: one line of text each way (UTF-8, ending in a newline).
    client -> server   a radius            2.5
    server -> client   the area            19.634954084936208
                       or an error         ERROR radius must be a number
A client may send many radii on one connection. "quit" or closing the
connection ends the session. Blank lines are ignored.
"""

import argparse
import math
import os
import socket
import threading
import time

DEFAULT_PORT = 8000
MAX_LINE = 1024          # longest request line we read at once


def log(message):
    """Print with the time and the name of the thread that is printing."""
    now = time.strftime("%H:%M:%S")
    print(f"{now} [{threading.current_thread().name}] {message}", flush=True)


def compute_reply(request):
    """Turn one request line into one reply line. No networking in here."""
    try:
        radius = float(request)
    except ValueError:
        return "ERROR radius must be a number"
    if not math.isfinite(radius) or radius < 0:      # rejects nan, inf and -2
        return "ERROR radius must be a finite number >= 0"
    return str(math.pi * radius * radius)


def handle_client(conn, addr, args):
    """Talk to ONE client until it leaves. Runs in its own thread (except in --mode single)."""
    who = f"{addr[0]}:{addr[1]}"
    log(f"connected {who}   (threads running: {threading.active_count()})")
    conn.settimeout(args.idle_timeout)        # do not wait forever for a silent client
    served = 0
    try:
        # makefile() wraps the socket in a file object, so we can read whole lines.
        with conn, conn.makefile("r", encoding="utf-8", errors="replace") as reader:
            while True:
                line = reader.readline(MAX_LINE)
                if line == "":                 # "" means the client closed the connection
                    break
                request = line.strip()
                if request == "":
                    continue                   # ignore blank lines
                if request.lower() == "quit":
                    break
                if args.delay:
                    time.sleep(args.delay)     # simulate slow work
                reply = compute_reply(request)
                conn.sendall(f"{reply}\n".encode("utf-8"))
                served += 1
                log(f"{who} sent {request!r} -> {reply}")
    except socket.timeout:
        log(f"{who} was silent for {args.idle_timeout:g} s; disconnecting")
    except OSError as e:                       # e.g. the client crashed: connection reset
        log(f"{who} connection error: {e}")
    log(f"disconnected {who} after {served} request(s)")


def lan_address():
    """Best guess at this computer's address on the local network.

    connect() on a UDP socket sends no packet; it only makes the OS choose
    which network interface (and so which local IP) it would use.
    """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
            probe.connect(("10.255.255.255", 1))
            return probe.getsockname()[0]
    except OSError:
        return None


def make_listener(args):
    """socket() + bind() + listen(), for IPv4 or for IPv6-and-IPv4."""
    family = socket.AF_INET6 if args.ipv6 else socket.AF_INET
    listener = socket.socket(family, socket.SOCK_STREAM)
    if args.ipv6:
        # 0 = "dual stack": the IPv6 socket also accepts IPv4 clients.
        listener.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 0)
    if os.name != "nt":
        # Lets a restarted server reuse the port at once (macOS/Linux only;
        # on Windows this option would let two servers share a port).
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    listener.bind((args.host, args.port))
    listener.listen()
    # Wake up from accept() once a second, so Ctrl+C works on Windows too.
    listener.settimeout(1.0)
    return listener


def print_how_to_connect(args):
    log(f"Area server listening on {args.host} port {args.port} (mode: {args.mode})")
    everywhere = args.host in ("0.0.0.0", "::")
    local = "127.0.0.1" if everywhere else args.host
    log(f"  from this computer : python area_client.py --host {local} --port {args.port}")
    if everywhere:
        ip = lan_address()
        if ip:
            log(f"  from other computers: python area_client.py --host {ip} --port {args.port}")
    elif args.host in ("127.0.0.1", "::1", "localhost"):
        log("  (other computers cannot connect: the server listens on this computer only)")
    log("Press Ctrl+C to stop.")


def serve_then_release(conn, addr, args, slots):
    try:
        handle_client(conn, addr, args)
    finally:
        slots.release()                        # give the slot back, even after an error


def main():
    parser = argparse.ArgumentParser(description="Area server: replies with the area of a circle.")
    parser.add_argument("--host", help="address to listen on: 0.0.0.0 = every network "
                        "(the default), 127.0.0.1 = this computer only")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--mode", choices=["single", "thread", "limited"], default="thread",
                        help="single: one client at a time; thread: a new thread per client "
                        "(default); limited: a thread per client, at most --max-clients at once")
    parser.add_argument("--max-clients", type=int, default=10,
                        help="clients served at the same time in --mode limited (default 10)")
    parser.add_argument("--delay", type=float, default=0,
                        help="seconds to wait before each answer, to make the server 'slow'")
    parser.add_argument("--idle-timeout", type=float, default=300,
                        help="disconnect a client that sends nothing for this many seconds")
    parser.add_argument("--ipv6", action="store_true", help="listen on IPv6 (also accepts IPv4)")
    args = parser.parse_args()
    if args.host is None:
        args.host = "::" if args.ipv6 else "0.0.0.0"

    try:
        listener = make_listener(args)
    except OSError as e:
        raise SystemExit(f"Cannot listen on {args.host} port {args.port}: {e}\n"
                         "Is another server already using that port? Try --port 9000.")
    print_how_to_connect(args)
    slots = threading.Semaphore(args.max_clients)     # used by --mode limited
    client_number = 0

    try:
        while True:
            if args.mode == "limited":
                # Wait for a free slot BEFORE accepting. Meanwhile new clients
                # wait in the operating system's queue (the listen backlog).
                while not slots.acquire(timeout=1.0):
                    pass
            try:
                conn, addr = listener.accept()
            except socket.timeout:
                if args.mode == "limited":
                    slots.release()
                continue
            client_number += 1

            if args.mode == "single":
                # Serve this client completely before accepting the next one.
                handle_client(conn, addr, args)
            elif args.mode == "thread":
                threading.Thread(target=handle_client, args=(conn, addr, args),
                                 name=f"client-{client_number}", daemon=True).start()
            else:
                threading.Thread(target=serve_then_release, args=(conn, addr, args, slots),
                                 name=f"client-{client_number}", daemon=True).start()
    except KeyboardInterrupt:
        log("shutting down")
    finally:
        listener.close()


if __name__ == "__main__":
    main()
