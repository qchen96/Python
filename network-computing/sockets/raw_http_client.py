"""Lab 1.6, part B: speak Hypertext Transfer Protocol (HTTP) by hand over a plain socket.

Start the web server from part A first:  python -m http.server 8000 --bind 127.0.0.1
"""
import socket

HOST = "127.0.0.1"
PORT = 8000

# An HTTP request is just lines of text. Each line ends with "\r\n"
# (carriage return + line feed), and an empty line marks the end of the headers.
request = (
    "GET /hello.txt HTTP/1.1\r\n"
    f"Host: {HOST}:{PORT}\r\n"
    "Connection: close\r\n"
    "\r\n"
)

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))
client_socket.sendall(request.encode("ascii"))

# Read until the server closes the connection ("Connection: close" asked it to).
chunks = []
while True:
    data = client_socket.recv(4096)
    if not data:
        break
    chunks.append(data)
client_socket.close()

response = b"".join(chunks).decode("utf-8")
print(response.replace("\r\n", "\n"))   # print each "\r\n" line ending as a normal new line
