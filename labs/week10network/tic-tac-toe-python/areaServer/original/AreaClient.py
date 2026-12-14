import socket
import threading

def get_radius():
  """Prompts the user for a radius and returns it as a float."""
  while True:
    radius_str = input("Enter a radius (or 0 to quit): ")
    try:
      radius = float(radius_str.strip())
      if radius == 0:
        print("Terminating session.")
        return None
      return radius
    except ValueError:
      print("Invalid input. Please enter a number.")

def send_radius_get_area(host, port, radius):
  """Sends the radius to the server, receives the area, and prints it."""
  try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
      sock.connect((host, port))

      # Send radius to server
      sock.sendall(f"{radius}\n".encode())

      # Receive area from server
      data = sock.recv(1024).decode()
      area = float(data.strip())

      print(f"Radius = {radius}, Area (from server): {area}")

  except ConnectionError as e:
    print(f"Connection error: {e}")

def main():
  """Connects to the server, gets radius input from the user, and sends/receives data."""
  host = "localhost"
  port = 8000
  while True:
    radius = get_radius()
    if radius is None:
      break
    send_radius_get_area(host, port, radius)

if __name__ == "__main__":
  main()