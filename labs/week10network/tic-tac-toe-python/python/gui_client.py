"""Optional graphical TTT/1 client (Python + tkinter, which ships with Python).

    python gui_client.py                     # discover a server on the LAN
    python gui_client.py --host 127.0.0.1 --port 5612 --name Ada

Networking lesson inside: a GUI must never block. tkinter runs an event loop
on the main thread; if we called recv() there, the window would freeze. So a
background thread does the blocking reads and puts messages on a queue.Queue,
and the GUI polls that queue every 50 ms with root.after(). (Java Swing has the
same rule: use SwingUtilities.invokeLater.)
"""

import argparse
import queue
import socket
import sys
import threading
import tkinter as tk

from ttt_protocol import (DEFAULT_DISCOVERY_PORT, DEFAULT_TCP_PORT, EMPTY, PROTOCOL_VERSION,
                          LineReader, ProtocolError, discover_servers, send_msg)


class GuiClient:
    def __init__(self, root, sock, name, autoplay=False):
        self.root, self.sock, self.autoplay = root, sock, autoplay
        self.inbox = queue.Queue()
        self.my_mark = None
        self.my_turn = False
        self.board = EMPTY * 9
        self.result = None

        root.title("Tic-Tac-Toe (TTT/1)")
        self.status = tk.Label(root, text="Connecting...", font=("Arial", 14))
        self.status.grid(row=0, column=0, columnspan=3, pady=8)
        self.buttons = []
        for i in range(9):
            b = tk.Button(root, text=" ", width=4, height=2, font=("Arial", 28, "bold"),
                          command=lambda cell=i: self.click(cell))
            b.grid(row=1 + i // 3, column=i % 3)
            self.buttons.append(b)

        send_msg(sock, {"type": "HELLO", "name": name, "version": PROTOCOL_VERSION})
        threading.Thread(target=self.network_thread, daemon=True).start()
        root.after(50, self.process_inbox)

    def network_thread(self):
        """Background thread: blocking reads are fine here."""
        reader = LineReader(self.sock)
        try:
            while True:
                msg = reader.read_message()
                self.inbox.put(msg)          # None means "connection closed"
                if msg is None or msg["type"] == "GAME_OVER":
                    return
        except (OSError, ProtocolError) as e:
            self.inbox.put({"type": "ERROR", "message": f"network error: {e}"})
            self.inbox.put(None)

    def process_inbox(self):
        """GUI thread: handle every message that has arrived, then check again in 50 ms."""
        try:
            while True:
                msg = self.inbox.get_nowait()
                if msg is None:
                    if self.result is None:
                        self.status.config(text="Disconnected from server")
                    return                   # stop polling
                self.handle(msg)
        except queue.Empty:
            pass
        self.root.after(50, self.process_inbox)

    def handle(self, msg):
        kind = msg["type"]
        if kind == "WAITING":
            self.status.config(text="Waiting for an opponent...")
        elif kind == "START":
            self.my_mark = msg["mark"]
            self.root.title(f"Tic-Tac-Toe: you are {self.my_mark} vs {msg['opponent']}")
        elif kind == "STATE":
            self.show(msg["board"])
            self.my_turn = msg["turn"] == self.my_mark
            self.status.config(text="Your turn" if self.my_turn else f"Waiting for {msg['turn']}...")
            if self.my_turn and self.autoplay:
                self.root.after(200, lambda: self.click(self.board.index(EMPTY)))
        elif kind == "ERROR":
            self.status.config(text=f"Server: {msg['message']}")
        elif kind == "GAME_OVER":
            self.show(msg["board"])
            self.my_turn = False
            if msg["reason"] == "draw":
                self.result = "DRAW"
            else:
                self.result = "WIN" if msg["winner"] == self.my_mark else "LOSE"
            text = {"WIN": "You win!", "LOSE": "You lose.", "DRAW": "Draw."}[self.result]
            if msg["reason"] == "opponent_left":
                text = "Opponent left. " + text
            self.status.config(text=text)
            print(f"RESULT: {self.result} ({msg['reason']})")
            self.sock.close()
            if self.autoplay:
                self.root.after(500, self.root.destroy)

    def show(self, board):
        self.board = board
        for i, b in enumerate(self.buttons):
            b.config(text=" " if board[i] == EMPTY else board[i])

    def click(self, cell):
        if not self.my_turn or self.board[cell] != EMPTY:
            return
        self.my_turn = False                  # wait for the server's verdict
        send_msg(self.sock, {"type": "MOVE", "cell": cell})


def main():
    parser = argparse.ArgumentParser(description="TTT/1 Tic-Tac-Toe GUI client")
    parser.add_argument("--host")
    parser.add_argument("--port", type=int, default=DEFAULT_TCP_PORT)
    parser.add_argument("--name", default="Python GUI player")
    parser.add_argument("--discovery-port", type=int, default=DEFAULT_DISCOVERY_PORT)
    parser.add_argument("--autoplay", action="store_true", help="click automatically (for testing)")
    args = parser.parse_args()

    host, port = args.host, args.port
    if host is None:
        servers = discover_servers(args.discovery_port)
        if not servers:
            print("No server answered; use --host and --port.")
            sys.exit(1)
        host, port = servers[0]["host"], servers[0]["port"]
    try:
        sock = socket.create_connection((host, port), timeout=10)
        sock.settimeout(None)
    except OSError as e:
        print(f"Cannot connect to {host}:{port}: {e}")
        sys.exit(2)
    root = tk.Tk()
    GuiClient(root, sock, args.name, args.autoplay)
    root.mainloop()


if __name__ == "__main__":
    main()
