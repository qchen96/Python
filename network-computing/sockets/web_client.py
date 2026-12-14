"""Lab 1.6, part D: let Python's standard library do the HTTP work.

Start hello_web_server.py first.
"""
import urllib.request

url = "http://127.0.0.1:8080/"
with urllib.request.urlopen(url, timeout=5) as response:
    print("Status code :", response.status, response.reason)
    print("Content-Type:", response.headers["Content-Type"])
    body = response.read().decode("utf-8")
print("Body        :", body)
