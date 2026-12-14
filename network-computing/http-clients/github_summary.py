"""Lab 2.5: reusable API functions that can talk to the real GitHub API OR to the fake one.

The base_url parameter is the trick: the real program uses the default, and the tests
point it at mock_api_server.py on http://127.0.0.1:8001.

Run:  python github_summary.py octocat                              (real GitHub)
      python github_summary.py ada http://127.0.0.1:8001            (fake GitHub; start it first)
"""
import sys

import requests

GITHUB_API = "https://api.github.com"
TIMEOUT = 8


class UserNotFoundError(Exception):
    """Raised when the API answers 404 for a username."""


def get_profile(username, base_url=GITHUB_API):
    response = requests.get(f"{base_url}/users/{username}", timeout=TIMEOUT)
    if response.status_code == 404:
        raise UserNotFoundError(username)
    response.raise_for_status()
    return response.json()


def get_repos(username, base_url=GITHUB_API):
    response = requests.get(f"{base_url}/users/{username}/repos", params={"per_page": 100},
                            timeout=TIMEOUT)
    if response.status_code == 404:
        raise UserNotFoundError(username)
    response.raise_for_status()
    return response.json()


def summarize(username, base_url=GITHUB_API):
    """Return a small dict that describes one user: data in, data out, no printing."""
    profile = get_profile(username, base_url)
    repos = get_repos(username, base_url)
    counts = {}
    for repo in repos:
        if repo["language"]:
            counts[repo["language"]] = counts.get(repo["language"], 0) + 1
    return {
        "username": profile["login"],
        "name": profile.get("name") or "",
        "followers": profile["followers"],
        "repos": len(repos),
        "total_stars": sum(r["stargazers_count"] for r in repos),
        "top_language": max(counts, key=counts.get) if counts else "N/A",
    }


if __name__ == "__main__":
    user = sys.argv[1] if len(sys.argv) > 1 else "octocat"
    base = sys.argv[2] if len(sys.argv) > 2 else GITHUB_API
    try:
        print(summarize(user, base))
    except UserNotFoundError:
        print(f"No such user: {user}")
    except requests.exceptions.RequestException as error:
        print(f"Network problem: {error}")
