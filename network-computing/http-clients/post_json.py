"""Lab 2.6: send data TO a web API with POST, a JSON body and your own headers.

Start the fake API first (python mock_api_server.py), then run:  python post_json.py
"""
import json

import requests

new_note = {"title": "Lab 2.6", "tags": ["http", "json"], "done": False}
headers = {"User-Agent": "my-lab-client/1.0", "X-API-Key": "demo-key-123"}

response = requests.post("http://127.0.0.1:8001/echo", json=new_note, headers=headers, timeout=5)

print("Status code:", response.status_code, response.reason)    # 201 Created
print("What the server received:")
print(json.dumps(response.json(), indent=2))

# What did requests actually put on the wire?
sent = response.request
print("\nRequest line and headers that requests built for us:")
print(sent.method, sent.url)
for name in ("Content-Type", "Content-Length", "User-Agent", "X-API-Key"):
    print(f"  {name}: {sent.headers[name]}")
print("Body:", sent.body.decode("utf-8"))
