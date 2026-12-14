"""Lab 2.1: your first web API call with the requests library.

Run:  python first_request.py
"""
import requests

response = requests.get("https://api.github.com/users/octocat", timeout=10)

# 1. The status line: did it work?
print("Status code :", response.status_code, response.reason)

# 2. A few response headers: what kind of data came back, and how many calls are left?
print("Content-Type:", response.headers["Content-Type"])
print("Rate limit  :", response.headers.get("X-RateLimit-Remaining"), "of",
      response.headers.get("X-RateLimit-Limit"), "requests left this hour")

# 3. The body: JSON text, turned into a Python dict by .json()
data = response.json()
print("Type of data:", type(data).__name__, "with", len(data), "keys")
print(f"{data['login']} ({data['name']}) has {data['public_repos']} public repos "
      f"and {data['followers']:,} followers.")
