"""Lab 1.5: every message from one client goes to all the OTHER clients.

Starting point for the chat-server project (which adds nicknames and join/leave notices).
Press Ctrl+C to stop it.

Run:  python broadcast_server.py            (only this computer can connect)
      python broadcast_server.py 0.0.0.0    (Lab 1.7: other computers can connect too)
"""
import os
import socket
import sys
import threading

HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
PORT = 5050

clients = []                      # sockets of all connected clients, shared by all threads
clients_lock = threading.Lock()   # protects the clients list


def broadcast(message, sender_connection):
    """Send one line of text to every client except the sender."""
    data = (message + "\n").encode("utf-8")
    with clients_lock:
        for connection in clients:
            if connection is not sender_connection:
                try:
                    connection.sendall(data)
                except OSError:
                    pass          # that client is gone; its own thread will remove it


def handle_client(connection, client_address):
    """Runs in its own thread: relay every line from one client to the others."""
    name = f"client {client_address[1]}"      # use the client's port number as a simple name
    with clients_lock:
        clients.append(connection)
    print(f"{name} joined")

    reader = connection.makefile("r", encoding="utf-8")
    try:
        for line in reader:
            message = line.rstrip("\n")
            print(f"{name} says {message!r}")
            broadcast(f"{name}: {message}", connection)
    except ConnectionResetError:
        pass
    finally:
        with clients_lock:
            clients.remove(connection)
        reader.close()
        connection.close()
        print(f"{name} left")


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    if os.name != "nt":   # macOS and Linux only: allow restarting the server right away
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    server_socket.settimeout(1.0)     # lets Ctrl+C work on Windows
    print(f"Broadcast server listening on {HOST}:{PORT} (press Ctrl+C to stop)")
    try:
        while True:
            try:
                connection, client_address = server_socket.accept()
            except socket.timeout:
                continue
            threading.Thread(target=handle_client,
                             args=(connection, client_address), daemon=True).start()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server_socket.close()


if __name__ == "__main__":
    main()
