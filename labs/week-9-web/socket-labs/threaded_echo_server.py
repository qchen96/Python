"""Lab 1.4: a line echo server that serves many clients at the same time.

Each client gets its own thread. A lock protects the shared connection counter.
Press Ctrl+C to stop it.
"""
import os
import socket
import threading

HOST = "127.0.0.1"
PORT = 5050

connection_count = 0                  # shared by all threads
count_lock = threading.Lock()         # only one thread at a time may change connection_count


def handle_client(connection, client_address):
    """Runs in its own thread: echo every line from one client."""
    global connection_count
    with count_lock:                  # take the lock; it is released automatically afterward
        connection_count += 1
        client_number = connection_count
    thread_name = threading.current_thread().name
    print(f"[{thread_name}] client #{client_number} connected from {client_address}")

    reader = connection.makefile("r", encoding="utf-8")
    try:
        for line in reader:
            message = line.rstrip("\n")
            print(f"[{thread_name}] client #{client_number} says {message!r}")
            connection.sendall(f"Echo: {message}\n".encode("utf-8"))
    except ConnectionResetError:
        pass                          # the client vanished; treat it like a normal disconnect
    finally:
        reader.close()
        connection.close()
    print(f"[{thread_name}] client #{client_number} disconnected")


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    if os.name != "nt":   # macOS and Linux only: allow restarting the server right away
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    server_socket.settimeout(1.0)     # lets Ctrl+C work on Windows (see Lab 1.3)
    print(f"Threaded echo server listening on {HOST}:{PORT} (press Ctrl+C to stop)")
    try:
        while True:
            try:
                connection, client_address = server_socket.accept()
            except socket.timeout:
                continue
            thread = threading.Thread(target=handle_client,
                                      args=(connection, client_address), daemon=True)
            thread.start()            # the loop goes straight back to accept()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server_socket.close()


if __name__ == "__main__":
    main()
