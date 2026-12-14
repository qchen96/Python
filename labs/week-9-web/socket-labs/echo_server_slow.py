"""Lab 1.2: a minimal echo server. It serves ONE client, then stops."""
import socket
import time

HOST = "127.0.0.1"   # loopback address: only programs on this same computer can connect
PORT = 5050          # any free port number from 1024 to 65535 would work

# Step 1: create the socket.
#   AF_INET     = "Address Family: Internet" (Internet Protocol version 4 addresses)
#   SOCK_STREAM = a Transmission Control Protocol (TCP) byte stream
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Step 2: bind = claim this address and port for this program.
server_socket.bind((HOST, PORT))

# Step 3: listen = start accepting connection requests.
server_socket.listen()
print(f"Echo server listening on {HOST}:{PORT}")

# Step 4: accept = wait (block) until a client connects.
connection, client_address = server_socket.accept()
print(f"Connected by {client_address}")
time.sleep(1)   # NEW: pretend the server is busy for one second

# Step 5: receive bytes and send the same bytes back, until the client hangs up.
while True:
    data = connection.recv(1024)      # wait for up to 1024 bytes
    if not data:                      # empty bytes means the client closed the connection
        break
    print(f"Received {len(data)} bytes: {data!r}")
    connection.sendall(data)          # echo the same bytes back

# Step 6: close both sockets.
connection.close()
server_socket.close()
print("Client disconnected. Server stopped.")
