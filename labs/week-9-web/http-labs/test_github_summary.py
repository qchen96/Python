"""Lab 2.5: test API code against the fake GitHub API instead of the real one.

Run:  python -m pytest -v test_github_summary.py
(The fixture below starts mock_api_server.py by itself; you do not need to start it.)
"""
import threading

import pytest

from github_summary import UserNotFoundError, summarize
from mock_api_server import make_server

BASE = "http://127.0.0.1:8001"


@pytest.fixture(scope="module", autouse=True)
def fake_github():
    server = make_server(8001)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield
    server.shutdown()
    server.server_close()


def test_total_stars_are_added_up():
    assert summarize("ada", BASE)["total_stars"] == 120 + 45 + 7


def test_top_language_ignores_repos_without_a_language():
    assert summarize("ada", BASE)["top_language"] == "Python"


def test_profile_fields_are_copied():
    result = summarize("grace", BASE)
    assert result["name"] == "Grace Hopper"
    assert result["followers"] == 1906
    assert result["repos"] == 2


def test_unknown_user_raises_our_own_exception():
    with pytest.raises(UserNotFoundError):
        summarize("nobody-here", BASE)
