"""Lab 3.1: the smallest useful Flask application.

Run:  python hello_flask.py        then open http://127.0.0.1:5000/
Press Ctrl+C to stop it.
"""
from datetime import datetime

from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)


@app.route("/")                           # a URL path ...
def home():                               # ... is connected to a Python function
    return "<h1>Hello, web!</h1><p>Try <a href='/hello/Ada'>/hello/Ada</a> and " \
           "<a href='/time'>/time</a>.</p>"


@app.route("/hello/<name>")               # <name> is a variable part of the URL
def hello(name):
    times = request.args.get("times", "1")    # a query parameter: /hello/Ada?times=3
    if not times.isdigit() or not 1 <= int(times) <= 10:
        return "times must be a whole number from 1 to 10", 400   # (body, status code)
    # escape() turns < and > into &lt; and &gt;: never put raw user input into HTML
    return "<br>".join([f"Hello, {escape(name)}!"] * int(times))


@app.route("/time")
def time_now():
    # Return a dict and Flask sends it as JSON: the first step towards a web API.
    return {"server_time": datetime.now().isoformat(timespec="seconds"),
            "your_browser": request.headers.get("User-Agent", "unknown")[:60]}


if __name__ == "__main__":
    app.run(debug=True)                   # debug=True: reload on save, show errors in the browser
