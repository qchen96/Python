"""Lab 1.1: ask the operating system for some basic network facts."""
import socket

print("This computer's name:", socket.gethostname())

# "localhost" is the name every computer uses for itself.
print("Address of 'localhost':", socket.gethostbyname("localhost"))

# Ask the Domain Name System (DNS) to turn a web site name into an IP address.
web_site = "www.pace.edu"
print(f"Address of '{web_site}':", socket.gethostbyname(web_site))
