"""Step 1: the smallest useful TCP server.

It serves ONE client, answers ONE request, and exits. Run it first:

    python step1_server.py

then, in a second terminal:

    python step1_client.py

The six numbered steps below are the same in every language: Python, Java,
C and JavaScript all call the operating system's socket interface.
"""

import math
import socket

HOST = "127.0.0.1"   # "this computer only" (also called localhost)
PORT = 8000          # any free number from 1024 to 65535

# 1. socket(): ask the operating system for a TCP endpoint
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. bind(): claim an address and a port number on this computer
server.bind((HOST, PORT))

# 3. listen(): start accepting connection requests
server.listen()
print(f"Waiting for one client on {HOST}:{PORT} ...")

# 4. accept(): wait for a client; returns a NEW socket for talking to it
conn, addr = server.accept()
print("Client connected from", addr)

# 5. recv() and sendall(): exchange bytes
data = conn.recv(1024)                  # bytes, for example b"2.5\n"
radius = float(data.decode().strip())   # bytes -> str -> float
area = math.pi * radius * radius
conn.sendall(f"{area}\n".encode())      # str -> bytes
print(f"radius {radius} -> area {area}")

# 6. close(): hang up, and give the port back
conn.close()
server.close()
