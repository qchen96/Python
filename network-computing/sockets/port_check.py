"""Lab 1.1: is any program listening on a port?

Run:  python port_check.py 5050                  (a port on this computer)
      python port_check.py 5050 192.168.1.23     (a port on another computer)
"""
import socket
import sys

port = int(sys.argv[1]) if len(sys.argv) > 1 else 5050
host = sys.argv[2] if len(sys.argv) > 2 else "127.0.0.1"

test_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
test_socket.settimeout(3)                      # give up after 3 seconds
result = test_socket.connect_ex((host, port))  # 0 means "the connection worked"
test_socket.close()

if result == 0:
    print(f"Port {port} on {host} is OPEN: a server program is listening there.")
else:
    print(f"Port {port} on {host} is CLOSED: nothing listens there (error code {result}).")
