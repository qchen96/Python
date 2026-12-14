"""TTT/1 Tic-Tac-Toe terminal client (Python, standard library only).

    python client.py                        # find a server on the LAN, then play
    python client.py --host 192.168.1.20    # connect to a known server
    python client.py --list                 # just list the servers that answer
    python client.py --bot                  # let the computer play (for testing)

Works with the Python server and the Java server, against Python or Java opponents,
because everyone speaks the same protocol (../PROTOCOL.md).
"""

import argparse
import socket
import sys
import time

from ttt_protocol import (DEFAULT_DISCOVERY_PORT, DEFAULT_TCP_PORT, EMPTY, PROTOCOL_VERSION,
                          LineReader, ProtocolError, discover_servers, render_board, send_msg)


class Chooser:
    """Decides the next move: asks a human, or plays automatically (--bot / --moves)."""

    def __init__(self, bot, scripted_moves, delay):
        self.bot = bot or bool(scripted_moves)
        self.script = list(scripted_moves)
        self.delay = delay

    def choose(self, board):
        if self.bot:
            time.sleep(self.delay)
            if self.script:
                return self.script.pop(0)           # next scripted cell (may be illegal on purpose)
            return board.index(EMPTY)               # first free cell
        while True:
            text = input("Your move (1-9, q to quit): ").strip().lower()
            if text == "q":
                return None
            if text.isdigit() and 1 <= int(text) <= 9:
                cell = int(text) - 1
                if board[cell] == EMPTY:
                    return cell
                print("That cell is taken.")
            else:
                print("Please type a number from 1 to 9.")


def pick_server(args):
    if args.host:
        return args.host, args.port
    print(f"Looking for servers (UDP broadcast to port {args.discovery_port})...")
    servers = discover_servers(args.discovery_port)
    if not servers:
        print("No server answered. Start one, or use --host IP --port PORT.")
        sys.exit(1)
    for i, s in enumerate(servers, 1):
        print(f"  [{i}] {s['name']} at {s['host']}:{s['port']}")
    if args.list:
        sys.exit(0)
    chosen = servers[0]
    print(f"Using {chosen['name']} at {chosen['host']}:{chosen['port']}")
    return chosen["host"], chosen["port"]


def play(sock, name, chooser):
    reader = LineReader(sock)
    send_msg(sock, {"type": "HELLO", "name": name, "version": PROTOCOL_VERSION})
    my_mark = None
    board = EMPTY * 9
    my_turn = False

    def make_move():
        cell = chooser.choose(board)
        if cell is None:
            send_msg(sock, {"type": "QUIT"})
            print("You quit.")
            return False
        send_msg(sock, {"type": "MOVE", "cell": cell})
        return True

    while True:
        msg = reader.read_message()
        if msg is None:
            print("The server closed the connection.")
            return
        kind = msg["type"]
        if kind == "WELCOME":
            print(f"Connected to {msg.get('server')}.")
        elif kind == "WAITING":
            print("Waiting for an opponent...")
        elif kind == "START":
            my_mark = msg["mark"]
            print(f"Game {msg['game']} started. You are {my_mark}; your opponent is {msg['opponent']}.")
        elif kind == "STATE":
            board = msg["board"]
            print("\n" + render_board(board) + "\n")
            my_turn = msg["turn"] == my_mark
            if my_turn:
                if not make_move():
                    return
            else:
                print(f"Waiting for {msg['turn']} to move...")
        elif kind == "ERROR":
            print(f"Server says: {msg.get('message')}")
            if my_turn and not make_move():           # our move was rejected: try again
                return
        elif kind == "GAME_OVER":
            print("\n" + render_board(msg["board"]) + "\n")
            reason, winner = msg["reason"], msg.get("winner")
            if reason == "draw":
                result = "DRAW"
                print("It's a draw.")
            elif winner == my_mark:
                result = "WIN"
                print("Your opponent left. You win!" if reason == "opponent_left" else "You win!")
            else:
                result = "LOSE"
                print("You lose.")
            print(f"RESULT: {result} ({reason})")       # one fixed line that test scripts look for
            return
        # Unknown message types are ignored (forward compatibility).


def main():
    parser = argparse.ArgumentParser(description="TTT/1 Tic-Tac-Toe client (Python)")
    parser.add_argument("--host", help="server IP or hostname (default: discover on the LAN)")
    parser.add_argument("--port", type=int, default=DEFAULT_TCP_PORT)
    parser.add_argument("--name", default="Python player")
    parser.add_argument("--discovery-port", type=int, default=DEFAULT_DISCOVERY_PORT)
    parser.add_argument("--list", action="store_true", help="list servers on the LAN and exit")
    parser.add_argument("--bot", action="store_true", help="play automatically (first free cell)")
    parser.add_argument("--moves", default="", help="scripted cells 0-8, e.g. 4,0,8 (implies --bot)")
    parser.add_argument("--delay", type=float, default=0.0, help="bot thinking time in seconds")
    args = parser.parse_args()

    host, port = pick_server(args)
    moves = [int(m) for m in args.moves.split(",") if m.strip()]
    chooser = Chooser(args.bot, moves, args.delay)
    try:
        # create_connection() resolves the name and performs the TCP 3-way handshake.
        with socket.create_connection((host, port), timeout=10) as sock:
            sock.settimeout(None)   # after connecting, wait as long as the game takes
            play(sock, args.name, chooser)
    except ConnectionRefusedError:
        print(f"Connection refused: nothing is listening on {host}:{port}.")
        sys.exit(2)
    except socket.timeout:
        print(f"Timed out connecting to {host}:{port} (firewall? wrong IP?).")
        sys.exit(2)
    except (ProtocolError, OSError) as e:
        print(f"Network error: {e}")
        sys.exit(2)
    except (KeyboardInterrupt, EOFError):
        print("\nBye.")


if __name__ == "__main__":
    main()
