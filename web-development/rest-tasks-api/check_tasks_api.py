"""Lab 4.5: a contract test. It checks, over the network, that ANY server keeps the Tasks API
contract: your own laptop, a classmate's laptop, a VM or a cloud server.

Run:  python check_tasks_api.py                           (http://127.0.0.1:5000)
      python check_tasks_api.py http://192.168.1.23:5000  (somebody else's server)
It creates one task, changes it and deletes it again, so the server's data is left as it was.
"""
import sys
import time

import requests

BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:5000").rstrip("/")
passed = failed = 0


def check(name, condition, detail=""):
    global passed, failed
    if condition:
        passed += 1
        print(f"  PASS  {name}")
    else:
        failed += 1
        print(f"  FAIL  {name}  {detail}")


def call(method, path, **kwargs):
    start = time.perf_counter()
    response = requests.request(method, BASE + path, timeout=10, **kwargs)
    call.ms.append((time.perf_counter() - start) * 1000)
    return response


call.ms = []

print(f"Checking the Tasks API contract at {BASE}")
try:
    r = call("GET", "/api/tasks")
except requests.exceptions.RequestException as error:
    sys.exit(f"Cannot reach {BASE}: {error}")
check("GET /api/tasks -> 200 and a JSON list", r.status_code == 200 and isinstance(r.json(), list),
      r.status_code)
check("responses are JSON", r.headers.get("Content-Type", "").startswith("application/json"))

r = call("POST", "/api/tasks", json={"title": "contract test", "priority": "high"})
task = r.json() if r.status_code == 201 else {}
check("POST /api/tasks -> 201 Created", r.status_code == 201, r.status_code)
check("POST sends a Location header", r.headers.get("Location", "").endswith(f"/api/tasks/{task.get('id')}"))
check("the new task has id, title, done=false, priority",
      task.get("title") == "contract test" and task.get("done") is False and task.get("priority") == "high")
path = f"/api/tasks/{task.get('id')}"

r = call("GET", path)
check(f"GET {path} -> 200 and the same task", r.status_code == 200 and r.json() == task)
r = call("PATCH", path, json={"done": True})
check(f"PATCH {path} -> done is true", r.status_code == 200 and r.json().get("done") is True)
r = call("PUT", path, json={"title": "only a title"})
check("PUT without every field -> 400", r.status_code == 400, r.status_code)
r = call("POST", "/api/tasks", json={"title": ""})
check("POST an empty title -> 400 with a detail", r.status_code == 400 and r.json().get("detail"))
r = call("POST", "/api/tasks", data="not json", headers={"Content-Type": "text/plain"})
check("POST a body that is not JSON -> 400", r.status_code == 400, r.status_code)
r = call("DELETE", path)
check(f"DELETE {path} -> 204 No Content", r.status_code == 204, r.status_code)
r = call("GET", path)
check(f"GET {path} after DELETE -> 404 with a JSON error", r.status_code == 404 and "error" in r.json())

ms = sorted(call.ms)
print(f"\n{passed} passed, {failed} failed. {len(ms)} calls, median {ms[len(ms) // 2]:.1f} ms each.")
sys.exit(1 if failed else 0)
