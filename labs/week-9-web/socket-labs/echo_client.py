"""Lab 1.2: a minimal echo client. Start echo_server.py first."""
import socket

HOST = "127.0.0.1"
PORT = 5050

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))                    # Step 1: connect to the server
print(f"Connected to {HOST}:{PORT}")

message = "Hello, server!"
client_socket.sendall(message.encode("utf-8"))         # Step 2: text -> bytes -> network

reply = client_socket.recv(1024)                       # Step 3: wait for the reply
print(f"Server replied: {reply.decode('utf-8')}")

client_socket.close()                                  # Step 4: hang up
