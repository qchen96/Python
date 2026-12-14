"""Lab 1.3, part B: an interactive client that sends one line per message."""
import socket

HOST = "127.0.0.1"
PORT = 5050

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))
reader = client_socket.makefile("r", encoding="utf-8")
print("Connected. Type a message and press Enter. Type quit to leave.")

while True:
    message = input("You: ")
    if message.strip().lower() == "quit":
        break
    client_socket.sendall((message + "\n").encode("utf-8"))  # "\n" ends one message
    reply = reader.readline()             # wait for one complete line back
    if not reply:                         # "" means the server closed the connection
        print("The server closed the connection.")
        break
    print(f"Server: {reply.rstrip()}")

reader.close()
client_socket.close()
print("Disconnected.")
