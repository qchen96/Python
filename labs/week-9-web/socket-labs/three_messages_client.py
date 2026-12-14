"""Lab 1.3, part A: send three messages very quickly, then read the reply."""
import socket

HOST = "127.0.0.1"
PORT = 5050

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

for message in ["Hello!", "How are you?", "Bye!"]:
    client_socket.sendall(message.encode("utf-8"))
    print(f"Sent: {message}")

reply = client_socket.recv(1024)
print(f"Server replied: {reply.decode('utf-8')}")
client_socket.close()
