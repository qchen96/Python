"""Labs 5.4 and 6.4: check, over the network, that an ML service keeps its REST contract.
It works against your laptop, a classmate's laptop, or your AWS server.

Run:  python check_ml_service.py                         (http://127.0.0.1:5000)
      python check_ml_service.py http://3.91.20.15       (your AWS server, through Nginx)
"""
import sys
import time

import requests

BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:5000").rstrip("/")
passed = failed = 0
times = []


def check(name, condition, detail=""):
    global passed, failed
    passed, failed = passed + bool(condition), failed + (not condition)
    print(f"  {'PASS' if condition else 'FAIL'}  {name}" + ("" if condition else f"  {detail}"))


def call(method, path, **kwargs):
    start = time.perf_counter()
    response = requests.request(method, BASE + path, timeout=15, **kwargs)
    times.append((time.perf_counter() - start) * 1000)
    return response


print(f"Checking the ML service at {BASE}")
try:
    r = call("GET", "/api/health")
except requests.exceptions.RequestException as error:
    sys.exit(f"Cannot reach {BASE}: {error}")
check("GET /api/health -> 200, status ok", r.status_code == 200 and r.json().get("status") == "ok",
      r.status_code)

r = call("GET", "/api/models")
models = {m["name"]: m for m in r.json()} if r.ok else {}
check("GET /api/models lists iris and digits", {"iris", "digits"} <= set(models), list(models))
check("every model says its inputs, classes and accuracy",
      all({"features", "classes", "metrics"} <= set(m) for m in models.values()))

r = call("POST", "/api/models/iris/predict", json={"features": [5.1, 3.5, 1.4, 0.2]})
check("iris 5.1 3.5 1.4 0.2 -> setosa", r.ok and r.json()["predictions"][0]["label"] == "setosa",
      r.text[:120])
r = call("POST", "/api/models/iris/predict",
         json={"instances": [[5.1, 3.5, 1.4, 0.2], [6.4, 3.2, 4.5, 1.5], [6.3, 3.3, 6.0, 2.5]]})
labels = [p["label"] for p in r.json().get("predictions", [])] if r.ok else []
check("a batch of 3 -> setosa, versicolor, virginica", labels == ["setosa", "versicolor", "virginica"],
      labels)

seven = [0, 0, 7, 8, 13, 16, 15, 1, 0, 0, 7, 7, 4, 11, 12, 0, 0, 0, 0, 0, 8, 13, 1, 0, 0, 4, 8, 8,
         15, 15, 6, 0, 0, 2, 11, 15, 15, 4, 0, 0, 0, 0, 0, 16, 5, 0, 0, 0, 0, 0, 9, 15, 1, 0, 0, 0,
         0, 0, 13, 5, 0, 0, 0, 0]          # the first 7 in scikit-learn's digits dataset
r = call("POST", "/api/models/digits/predict", json={"features": seven})
check("a handwritten 7 from the dataset -> 7", r.ok and r.json()["predictions"][0]["label"] == "7",
      r.text[:120])

r = call("POST", "/api/models/iris/predict", json={"features": [1, 2]})
check("a wrong number of inputs -> 400 with a reason", r.status_code == 400 and r.json().get("detail"),
      r.status_code)
r = call("POST", "/api/models/iris/predict", data="hello", headers={"Content-Type": "text/plain"})
check("a body that is not JSON -> 400", r.status_code == 400, r.status_code)
r = call("POST", "/api/models/nope/predict", json={"features": [1]})
check("an unknown model -> 404 with a JSON error", r.status_code == 404 and "error" in r.json(),
      r.status_code)
r = call("GET", "/demo/digits")
check("the demo page /demo/digits loads", r.status_code == 200 and "Draw a digit" in r.text, r.status_code)

times.sort()
print(f"\n{passed} passed, {failed} failed. {len(times)} calls: median {times[len(times) // 2]:.0f} ms, "
      f"slowest {times[-1]:.0f} ms.")
sys.exit(1 if failed else 0)
