"""Lab 2.5: a tiny FAKE GitHub API on your own computer, built with the standard library.

It answers the same URLs as https://api.github.com for three made-up users, so you can
develop and test API code without the Internet and without hitting the rate limit.

Run:  python mock_api_server.py          then open http://127.0.0.1:8001/users/ada
Press Ctrl+C to stop it.
"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

USERS = {
    "ada":   {"login": "ada", "name": "Ada Lovelace", "public_repos": 3, "followers": 1815},
    "alan":  {"login": "alan", "name": "Alan Turing", "public_repos": 2, "followers": 1912},
    "grace": {"login": "grace", "name": "Grace Hopper", "public_repos": 2, "followers": 1906},
}
REPOS = {
    "ada":   [{"name": "analytical-engine", "stargazers_count": 120, "language": "Python"},
              {"name": "bernoulli-notes", "stargazers_count": 45, "language": "Python"},
              {"name": "poetical-science", "stargazers_count": 7, "language": None}],
    "alan":  [{"name": "enigma-bombe", "stargazers_count": 300, "language": "Java"},
              {"name": "imitation-game", "stargazers_count": 95, "language": "Python"}],
    "grace": [{"name": "cobol", "stargazers_count": 60, "language": "COBOL"},
              {"name": "first-bug", "stargazers_count": 250, "language": "Python"}],
}


class FakeGitHub(BaseHTTPRequestHandler):
    def do_GET(self):
        parts = self.path.split("?")[0].strip("/").split("/")     # "/users/ada/repos" -> [...]
        if len(parts) == 2 and parts[0] == "users" and parts[1] in USERS:
            self.send_json(200, USERS[parts[1]])
        elif len(parts) == 3 and parts[0] == "users" and parts[2] == "repos" and parts[1] in REPOS:
            self.send_json(200, REPOS[parts[1]])
        else:
            self.send_json(404, {"message": "Not Found"})

    def do_POST(self):
        """Lab 2.6: POST /echo sends back what it received, so you can see your own request."""
        if self.path != "/echo":
            self.send_json(404, {"message": "Not Found"})
            return
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length).decode("utf-8")
        try:
            received = json.loads(raw) if raw else None
        except json.JSONDecodeError:
            self.send_json(400, {"message": "The body is not valid JSON", "body": raw})
            return
        self.send_json(201, {"you_sent": received,
                             "content_type": self.headers.get("Content-Type"),
                             "user_agent": self.headers.get("User-Agent"),
                             "api_key": self.headers.get("X-API-Key")})

    def send_json(self, status, data):
        body = json.dumps(data, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def make_server(port=8001):
    return ThreadingHTTPServer(("127.0.0.1", port), FakeGitHub)


if __name__ == "__main__":
    server = make_server()
    print("Fake GitHub API on http://127.0.0.1:8001 (users: ada, alan, grace). Ctrl+C stops it.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
