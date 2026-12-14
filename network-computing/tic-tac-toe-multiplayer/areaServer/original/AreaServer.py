import socket
import threading
import math

# Maximum number of clients the server can serve simultaneously
MAX_THREADS = 10

def handle_client(conn, addr):
  """Handles a client connection by receiving radius, calculating area, and sending it back."""
  try:
    with conn:
      # Create input and output streams
      client_input = conn.makefile('r')
      client_output = conn.makefile('w')

      while True:
        # Read radius from client
        try:
          radius = float(client_input.readline().strip())
        except ValueError:
          print(f"Client {addr} sent invalid value. Closing connection.")
          break

        # Calculate area
        area = math.pi * radius * radius

        # Send area back to client
        client_output.write(f"{area}\n")
        client_output.flush()

        # Print to console
        print(f"Client {addr}: Radius = {radius}, Area = {area}")

  except ConnectionError as e:
    print(f"Connection error with client {addr}: {e}")

def start_server(port=8000):
  """Starts the server on the specified port."""
  server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
  server_socket.bind(('', port))
  server_socket.listen()

  print(f"Server listening on port {port}")

  active_threads = 0
  while True:
    if active_threads >= MAX_THREADS:
      print(f"Maximum number of threads reached ({MAX_THREADS}). Waiting...")
      time.sleep(1)  # Adjust wait time as needed
      continue

    conn, addr = server_socket.accept()
    print(f"Client connected from {addr}")

    # Create a new thread to handle the client
    thread = threading.Thread(target=handle_client, args=(conn, addr))
    thread.start()
    active_threads += 1

if __name__ == "__main__":
  start_server()