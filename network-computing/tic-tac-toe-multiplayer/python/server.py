"""TTT/1 Tic-Tac-Toe server (Python, standard library only).

    python server.py                       # TCP 5612, discovery on UDP 5613
    python server.py --port 6000 --name "Room 2" --no-discovery

Design: one thread per connected client ("thread-per-connection").
  * main thread       : accept() new TCP connections, start a handler thread each
  * handler threads   : read that client's messages, call into Lobby / Game
  * discovery thread  : answer UDP DISCOVER datagrams
Shared objects (the Lobby and each Game) are protected by locks, because two
handler threads may touch the same Game at the same time.
"""

import argparse
import itertools
import json
import logging
import os
import socket
import threading

from ttt_protocol import (DEFAULT_DISCOVERY_PORT, DEFAULT_TCP_PORT, EMPTY, ENCODING,
                          PROTOCOL_VERSION, LineReader, ProtocolError, error_msg,
                          send_msg, winner)

HELLO_TIMEOUT = 30  # seconds a new client has to send HELLO

log = logging.getLogger("ttt-server")


class Player:
    """One connected client."""

    def __init__(self, sock, addr):
        self.sock = sock
        self.addr = addr              # (ip, port) of the client
        self.name = "?"
        self.mark = None              # "X" or "O" once in a game
        self.game = None
        self._send_lock = threading.Lock()

    def send(self, msg):
        # Several threads may send to the same player (its own handler and the
        # opponent's handler), so sends are serialised with a lock. Otherwise
        # two messages could interleave on the wire.
        with self._send_lock:
            try:
                send_msg(self.sock, msg)
            except OSError:
                pass  # the client is gone; its own handler thread will clean up

    def __str__(self):
        return f"{self.name}@{self.addr[0]}:{self.addr[1]}"


class Game:
    _ids = itertools.count(1)

    def __init__(self, player_x, player_o):
        self.id = next(Game._ids)
        self.board = [EMPTY] * 9
        self.players = {"X": player_x, "O": player_o}
        self.turn = "X"
        self.over = False
        self.lock = threading.Lock()
        player_x.mark, player_o.mark = "X", "O"
        player_x.game = player_o.game = self

    def opponent(self, player):
        return self.players["O" if player.mark == "X" else "X"]

    def _broadcast(self, msg):
        for p in self.players.values():
            p.send(msg)

    def _state(self):
        return {"type": "STATE", "board": "".join(self.board), "turn": self.turn}

    def start(self):
        for mark, p in self.players.items():
            p.send({"type": "START", "game": self.id, "mark": mark,
                    "opponent": self.opponent(p).name})
        self._broadcast(self._state())
        log.info("game %d started: X=%s O=%s", self.id, self.players["X"], self.players["O"])

    def move(self, player, cell):
        with self.lock:  # only one move is processed at a time per game
            if self.over:
                return player.send(error_msg("the game is over"))
            if player.mark != self.turn:
                return player.send(error_msg("it is not your turn"))
            # bool is a subclass of int in Python, so reject True/False explicitly.
            if not isinstance(cell, int) or isinstance(cell, bool) or not 0 <= cell <= 8:
                return player.send(error_msg("cell must be an integer from 0 to 8"))
            if self.board[cell] != EMPTY:
                return player.send(error_msg(f"cell {cell} is already taken"))

            self.board[cell] = player.mark
            w = winner(self.board)
            if w:
                self._finish(w, "win")
            elif EMPTY not in self.board:
                self._finish(None, "draw")
            else:
                self.turn = "O" if self.turn == "X" else "X"
                self._broadcast(self._state())

    def player_left(self, player):
        with self.lock:
            if self.over:
                return
            survivor = self.opponent(player)
            self.over = True
            survivor.send({"type": "GAME_OVER", "winner": survivor.mark,
                           "reason": "opponent_left", "board": "".join(self.board)})
            log.info("game %d: %s left; %s wins by default", self.id, player, survivor)

    def _finish(self, winning_mark, reason):  # caller holds self.lock
        self.over = True
        self._broadcast({"type": "GAME_OVER", "winner": winning_mark,
                         "reason": reason, "board": "".join(self.board)})
        log.info("game %d over: %s (%s)", self.id, winning_mark or "draw", reason)


class Lobby:
    """Pairs players in arrival order. At most one player waits at a time."""

    def __init__(self):
        self.lock = threading.Lock()
        self.waiting = None

    def join(self, player):
        with self.lock:
            if self.waiting is None:
                self.waiting = player
                # Sent while holding the lock, so a START can never overtake it.
                player.send({"type": "WAITING"})
                return
            game = Game(self.waiting, player)       # the earlier player is X
            self.waiting = None
        game.start()

    def leave(self, player):
        with self.lock:
            if self.waiting is player:
                self.waiting = None


def clean_name(raw):
    """Never trust input: force a short, printable string."""
    name = "".join(ch for ch in str(raw or "") if ch.isprintable()).strip()[:20]
    return name or "anonymous"


def handle_client(sock, addr, lobby, args):
    """Runs in its own thread, one per client."""
    player = Player(sock, addr)
    reader = LineReader(sock)
    log.info("connection from %s:%d", *addr)
    try:
        # --- handshake ---------------------------------------------------
        sock.settimeout(HELLO_TIMEOUT)
        msg = reader.read_message()
        if msg is None:
            return
        if msg["type"] != "HELLO":
            player.send(error_msg("first message must be HELLO"))
            return
        if msg.get("version") != PROTOCOL_VERSION:
            player.send(error_msg(f"unsupported version; this server speaks version {PROTOCOL_VERSION}"))
            return
        player.name = clean_name(msg.get("name"))
        player.send({"type": "WELCOME", "server": args.name, "version": PROTOCOL_VERSION})
        sock.settimeout(args.idle_timeout)
        lobby.join(player)

        # --- main loop: one message at a time ----------------------------
        while True:
            msg = reader.read_message()
            if msg is None:                       # client closed the connection
                break
            kind = msg["type"]
            if kind == "MOVE":
                if player.game is None:
                    player.send(error_msg("you are not in a game yet"))
                else:
                    player.game.move(player, msg.get("cell"))
            elif kind == "QUIT":
                break
            elif kind == "HELLO":
                player.send(error_msg("HELLO was already received"))
            else:
                player.send(error_msg(f"unknown message type {kind!r}"))
            if player.game is not None and player.game.over:
                break                              # protocol: close after GAME_OVER
    except socket.timeout:
        player.send(error_msg("timed out waiting for your message"))
    except ProtocolError as e:
        log.warning("protocol error from %s: %s", player, e)
        player.send(error_msg(str(e)))
    except OSError as e:                           # connection reset, etc.
        log.info("connection error with %s: %s", player, e)
    finally:
        lobby.leave(player)
        if player.game is not None:
            player.game.player_left(player)
        sock.close()
        log.info("disconnected %s", player)


def discovery_responder(args):
    """Answer UDP DISCOVER broadcasts so clients can find us without an IP address."""
    udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        udp.bind(("", args.discovery_port))       # "" = all interfaces
    except OSError as e:
        log.warning("discovery disabled: cannot bind UDP port %d (%s)", args.discovery_port, e)
        return
    log.info("discovery: answering on UDP port %d", args.discovery_port)
    reply = json.dumps({"type": "SERVER_INFO", "name": args.name,
                        "tcp_port": args.port, "version": PROTOCOL_VERSION}).encode(ENCODING)
    while True:
        try:
            data, addr = udp.recvfrom(2048)
            request = json.loads(data.decode(ENCODING))
            if isinstance(request, dict) and request.get("type") == "DISCOVER":
                udp.sendto(reply, addr)            # unicast reply to the asker
                log.info("discovery: answered %s:%d", *addr)
        except (ValueError, UnicodeDecodeError):
            continue                               # junk datagram; ignore it
        except OSError:
            continue                               # e.g. Windows ICMP reset on UDP


def main():
    parser = argparse.ArgumentParser(description="TTT/1 Tic-Tac-Toe server (Python)")
    parser.add_argument("--host", default="0.0.0.0",
                        help="interface to listen on (0.0.0.0 = all, 127.0.0.1 = this machine only)")
    parser.add_argument("--port", type=int, default=DEFAULT_TCP_PORT)
    parser.add_argument("--name", default="Tic-Tac-Toe Python server")
    parser.add_argument("--discovery-port", type=int, default=DEFAULT_DISCOVERY_PORT)
    parser.add_argument("--no-discovery", action="store_true", help="do not answer UDP discovery")
    parser.add_argument("--idle-timeout", type=float, default=300,
                        help="seconds a player may stay silent before being disconnected")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(threadName)s %(message)s",
                        datefmt="%H:%M:%S")

    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    if os.name != "nt":
        # Lets a restarted server reuse the port immediately (skips TIME_WAIT).
        # On Windows SO_REUSEADDR means something riskier, so we skip it there.
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    listener.bind((args.host, args.port))
    listener.listen()
    # A timeout lets Ctrl+C work on Windows, where accept() otherwise blocks it.
    listener.settimeout(1.0)
    log.info("Listening on TCP %s:%d as %r", args.host, args.port, args.name)

    if not args.no_discovery:
        threading.Thread(target=discovery_responder, args=(args,), daemon=True,
                         name="discovery").start()

    lobby = Lobby()
    try:
        while True:
            try:
                sock, addr = listener.accept()
            except socket.timeout:
                continue
            threading.Thread(target=handle_client, args=(sock, addr, lobby, args),
                             daemon=True, name=f"client-{addr[0]}:{addr[1]}").start()
    except KeyboardInterrupt:
        log.info("shutting down")
    finally:
        listener.close()


if __name__ == "__main__":
    main()
