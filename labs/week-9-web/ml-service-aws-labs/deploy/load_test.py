"""Lab 6.6: how many predictions per second can your server answer? Run it on your LAPTOP.

Many threads (the same idea as the threaded chat server) send requests at the same time.

Run:  python load_test.py http://YOUR-SERVER-IP                 (10 threads, 200 requests)
      python load_test.py http://YOUR-SERVER-IP 50 1000         (50 threads, 1000 requests)
Watch for 429 Too Many Requests: that is Nginx's rate limit protecting your server.
"""
import sys
import threading
import time
from collections import Counter

import requests

BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:5000").rstrip("/")
THREADS = int(sys.argv[2]) if len(sys.argv) > 2 else 10
TOTAL = int(sys.argv[3]) if len(sys.argv) > 3 else 200
URL = f"{BASE}/api/models/iris/predict"
BODY = {"features": [6.4, 3.2, 4.5, 1.5]}

statuses = Counter()
latencies = []
lock = threading.Lock()
remaining = [TOTAL]


def worker():
    session = requests.Session()                 # reuse one connection per thread
    while True:
        with lock:
            if remaining[0] == 0:
                return
            remaining[0] -= 1
        start = time.perf_counter()
        try:
            status = session.post(URL, json=BODY, timeout=15).status_code
        except requests.exceptions.RequestException:
            status = "error"
        elapsed = (time.perf_counter() - start) * 1000
        with lock:
            statuses[status] += 1
            if status == 200:
                latencies.append(elapsed)


print(f"Sending {TOTAL} predictions to {URL} with {THREADS} threads ...")
start = time.perf_counter()
threads = [threading.Thread(target=worker) for _ in range(THREADS)]
for t in threads:
    t.start()
for t in threads:
    t.join()
seconds = time.perf_counter() - start

print(f"Finished in {seconds:.1f} s: {TOTAL / seconds:.0f} requests per second")
for status, count in sorted(statuses.items(), key=str):
    meaning = {200: "OK", 429: "Too Many Requests (rate limit)", 502: "Bad Gateway (is gunicorn up?)",
               "error": "no answer"}.get(status, "")
    print(f"  {status}: {count:>5}  {meaning}")
if latencies:
    latencies.sort()
    print(f"Latency of successful calls: median {latencies[len(latencies) // 2]:.0f} ms, "
          f"95th percentile {latencies[int(len(latencies) * 0.95) - 1]:.0f} ms")
