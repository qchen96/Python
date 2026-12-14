"""Lab 2.4: everything that can go wrong with a web request, and how to handle it.

Run:  python safe_get.py
"""
import requests


def get_json(url, **kwargs):
    """GET a URL and return its JSON body, or None after printing a friendly message."""
    try:
        response = requests.get(url, timeout=5, **kwargs)
        response.raise_for_status()           # turns 4xx and 5xx status codes into an exception
        return response.json()
    except requests.exceptions.Timeout:
        print("  -> The server took too long to answer (timeout).")
    except requests.exceptions.ConnectionError:
        print("  -> Could not connect: no network, a wrong host name, or the server is down.")
    except requests.exceptions.HTTPError as error:
        status = error.response.status_code
        if status == 404:
            print("  -> 404 Not Found: check the spelling in the URL.")
        elif status in (403, 429):
            print(f"  -> {status}: rate limit reached. Wait a while, then try again.")
        else:
            print(f"  -> The server answered with an error: {error}")
    except requests.exceptions.JSONDecodeError:
        print("  -> The answer was not JSON.")
    return None


if __name__ == "__main__":
    tests = [
        ("A user who exists", "https://api.github.com/users/octocat"),
        ("A user who does not exist", "https://api.github.com/users/this-user-should-not-exist-xyz123"),
        ("A host that does not exist", "https://no-such-host.invalid/api"),
        ("A server that never answers", "http://10.255.255.1/"),
        ("A page that is not JSON", "https://www.pace.edu/"),
    ]
    for label, url in tests:
        print(f"{label}: {url}")
        data = get_json(url)
        if data is not None:
            print(f"  -> OK, got a {type(data).__name__} with {len(data)} items.")
