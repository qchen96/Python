"""Lab 1.3, part B: an echo server that reads one LINE (one message) at a time.

It serves clients one after another, never two at the same time.
Press Ctrl+C to stop it.
"""
import os
import socket

HOST = "127.0.0.1"
PORT = 5050

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
if os.name != "nt":   # macOS and Linux only: allow restarting the server right away
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((HOST, PORT))
server_socket.listen()
# On Windows, Ctrl+C cannot interrupt a waiting accept(). A one-second timeout makes
# accept() give up every second, which gives Python a chance to notice Ctrl+C.
server_socket.settimeout(1.0)
print(f"Line echo server listening on {HOST}:{PORT} (press Ctrl+C to stop)")

try:
    while True:
        try:
            connection, client_address = server_socket.accept()
        except socket.timeout:
            continue                   # nobody connected during the last second; wait again
        print(f"Connected by {client_address}")

        # makefile() wraps the socket in a file-like reader that collects bytes
        # until a newline arrives and decodes them to text for us.
        reader = connection.makefile("r", encoding="utf-8")
        try:
            for line in reader:        # one pass per message; ends when the client hangs up
                message = line.rstrip("\n")
                print(f"Received message: {message!r}")
                connection.sendall(f"Echo: {message}\n".encode("utf-8"))
        except ConnectionResetError:
            print("The client closed the connection abruptly.")
        print(f"{client_address} disconnected")
        reader.close()
        connection.close()
except KeyboardInterrupt:
    print("\nServer stopped.")
finally:
    server_socket.close()
