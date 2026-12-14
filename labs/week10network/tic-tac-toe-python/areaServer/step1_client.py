"""Step 1: the smallest useful TCP client.

Start step1_server.py first, then run:

    python step1_client.py
"""

import socket

HOST = "127.0.0.1"   # where the server runs
PORT = 8000          # the port the server is listening on

radius = input("Radius: ")

# 1. socket(): ask the operating system for a TCP endpoint
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. connect(): call the server (the OS picks a free port for our end)
client.connect((HOST, PORT))

# 3. sendall() and recv(): exchange bytes
client.sendall(f"{radius}\n".encode())
reply = client.recv(1024)
print("Area from server:", reply.decode().strip())

# 4. close(): hang up
client.close()
