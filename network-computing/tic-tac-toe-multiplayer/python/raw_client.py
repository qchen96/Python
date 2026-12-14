"""Talk TTT/1 by hand: type JSON lines, see every line the server sends.

    python raw_client.py --host 127.0.0.1 --port 5612

Try:  {"type":"HELLO","name":"me","version":1}
      {"type":"MOVE","cell":4}
      {"type":"MOVE","cell":"4"}        <- watch the server reject it
      this is not json                  <- and this

A second thread prints what arrives while the main thread waits for your typing:
the simplest way to do two blocking things at once.
"""

import argparse
import socket
import threading

from ttt_protocol import DEFAULT_TCP_PORT


def receiver(sock):
    with sock.makefile("r", encoding="utf-8", newline="\n") as stream:
        for line in stream:                      # one line = one message
            print(f"<<< {line.rstrip()}")
    print("<<< (server closed the connection; press Enter)")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=DEFAULT_TCP_PORT)
    args = parser.parse_args()
    sock = socket.create_connection((args.host, args.port))
    print(f"Connected to {args.host}:{args.port}. Type JSON lines; Ctrl+C to quit.")
    threading.Thread(target=receiver, args=(sock,), daemon=True).start()
    try:
        while True:
            line = input()
            sock.sendall((line + "\n").encode("utf-8"))
    except (KeyboardInterrupt, EOFError, OSError):
        pass
    finally:
        sock.close()


if __name__ == "__main__":
    main()
