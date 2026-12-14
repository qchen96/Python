"""Lab 1.5: a client that can receive messages WHILE you are typing.

A background thread prints whatever the server sends;
the main thread reads your keyboard and sends each line.

Run:  python broadcast_client.py                  (server on this computer)
      python broadcast_client.py 192.168.1.23     (Lab 1.7: server on another computer)
"""
import socket
import sys
import threading

HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
PORT = 5050


def listen_for_messages(client_socket):
    """Runs in a background thread: print every line that arrives."""
    reader = client_socket.makefile("r", encoding="utf-8")
    try:
        for line in reader:
            print(line, end="")
    except OSError:
        pass
    print("Disconnected from server.")


client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))
listener = threading.Thread(target=listen_for_messages, args=(client_socket,), daemon=True)
listener.start()

print("Connected. Type a message and press Enter. Type quit to leave.")
while True:
    message = input()
    if message.strip().lower() == "quit":
        break
    client_socket.sendall((message + "\n").encode("utf-8"))

client_socket.close()
