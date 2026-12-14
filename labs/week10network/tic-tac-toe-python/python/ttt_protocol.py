"""Shared code for the TTT/1 Tic-Tac-Toe protocol (see ../PROTOCOL.md).

Used by server.py, client.py and raw_client.py. Standard library only.

Contents
  * constants (ports, limits)
  * message framing: send_msg() and LineReader  (newline-delimited JSON over TCP)
  * game rules: winner(), render_board()
  * LAN discovery: discover_servers()  (UDP broadcast)
"""

import json
import socket
import time

PROTOCOL_VERSION = 1
DEFAULT_TCP_PORT = 5612        # game connections (TCP)
DEFAULT_DISCOVERY_PORT = 5613  # "is anybody out there?" (UDP)
MAX_LINE = 4096                # bytes; protects the server from huge "messages"
ENCODING = "utf-8"

EMPTY = "."
WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columns
    (0, 4, 8), (2, 4, 6),              # diagonals
]


class ProtocolError(Exception):
    """The peer sent something that is not a valid TTT/1 message."""


# --------------------------------------------------------------------------
# Framing: one JSON object per line
# --------------------------------------------------------------------------

def encode(msg):
    """dict -> bytes ready to send, e.g. b'{"type":"MOVE","cell":4}\\n'."""
    return (json.dumps(msg, separators=(",", ":")) + "\n").encode(ENCODING)


def send_msg(sock, msg):
    """Send one message. sendall() loops until every byte is handed to the OS."""
    sock.sendall(encode(msg))


class LineReader:
    """Turns the TCP *byte stream* back into *messages*.

    recv() returns whatever bytes have arrived so far: maybe half a message,
    maybe three. We keep a buffer and cut it at each newline.
    """

    def __init__(self, sock):
        self.sock = sock
        self.buffer = b""

    def read_message(self):
        """Return the next message as a dict, or None if the peer closed the connection."""
        while True:
            # 1. Do we already have a complete line in the buffer?
            newline = self.buffer.find(b"\n")
            if newline >= 0:
                line = self.buffer[:newline]
                self.buffer = self.buffer[newline + 1:]
                if len(line) > MAX_LINE:
                    raise ProtocolError("line too long")
                line = line.rstrip(b"\r")          # tolerate Windows/telnet line endings
                if line.strip():                   # skip blank lines
                    return parse_message(line)
                continue
            if len(self.buffer) > MAX_LINE:
                raise ProtocolError("line too long")
            # 2. No: wait for more bytes from the network.
            chunk = self.sock.recv(4096)
            if not chunk:                          # b"" means the peer closed (EOF)
                return None
            self.buffer += chunk


def parse_message(line):
    """bytes -> dict, checking the rules every TTT/1 message must follow."""
    try:
        msg = json.loads(line.decode(ENCODING))
    except (UnicodeDecodeError, ValueError) as e:
        raise ProtocolError(f"not valid JSON: {e}") from None
    if not isinstance(msg, dict) or not isinstance(msg.get("type"), str):
        raise ProtocolError("each message must be a JSON object with a string 'type' field")
    return msg


def error_msg(text):
    return {"type": "ERROR", "message": text}


# --------------------------------------------------------------------------
# Game rules
# --------------------------------------------------------------------------

def winner(board):
    """Return 'X' or 'O' if that player has three in a row, else None.

    `board` is a list or string of 9 cells containing 'X', 'O' or '.'.
    """
    for a, b, c in WIN_LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def render_board(board):
    """Pretty text board; empty cells show the number (1-9) a human types."""
    cells = [board[i] if board[i] != EMPTY else str(i + 1) for i in range(9)]
    rows = [f" {cells[r]} | {cells[r + 1]} | {cells[r + 2]}" for r in (0, 3, 6)]
    return "\n---+---+---\n".join(rows)


# --------------------------------------------------------------------------
# LAN discovery (UDP broadcast)
# --------------------------------------------------------------------------

def discover_servers(discovery_port=DEFAULT_DISCOVERY_PORT, timeout=1.5,
                     broadcast_addr="255.255.255.255"):
    """Broadcast a DISCOVER datagram and collect SERVER_INFO replies.

    Returns a list of dicts: {"host": ip, "port": tcp_port, "name": server_name}.
    """
    request = json.dumps({"type": "DISCOVER", "version": PROTOCOL_VERSION}).encode(ENCODING)
    found = []
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as udp:
        udp.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)   # allowed to broadcast
        # Ask the whole LAN, and also this machine directly (works even with no network).
        for target in (broadcast_addr, "127.0.0.1"):
            try:
                udp.sendto(request, (target, discovery_port))
            except OSError:
                pass   # e.g. no network interface for broadcast; try the next target
        deadline = time.monotonic() + timeout
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                break
            udp.settimeout(remaining)
            try:
                data, (ip, _port) = udp.recvfrom(2048)
            except socket.timeout:
                break
            except OSError:
                # On Windows an ICMP "port unreachable" can surface here; ignore it.
                continue
            try:
                info = json.loads(data.decode(ENCODING))
            except ValueError:
                continue
            if not isinstance(info, dict) or info.get("type") != "SERVER_INFO":
                continue
            entry = {"host": ip, "port": int(info.get("tcp_port", DEFAULT_TCP_PORT)),
                     "name": str(info.get("name", "?"))}
            # The same server may answer twice (broadcast + 127.0.0.1); keep one.
            if not any(e["name"] == entry["name"] and e["port"] == entry["port"] for e in found):
                found.append(entry)
    return found
