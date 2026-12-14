"""Lab 4.4: automated tests for the Tasks API, with a fresh in-memory database each time.

Run (from the tasks_api folder):  python -m pytest -v
"""
import pytest

from app import create_app
from models import db


@pytest.fixture
def client():
    app = create_app("sqlite:///:memory:")
    with app.test_client() as client:
        yield client
    with app.app_context():
        db.drop_all()


def add(client, title="Buy milk", **extra):
    return client.post("/api/tasks", json={"title": title, **extra})


def test_list_starts_empty(client):
    response = client.get("/api/tasks")
    assert response.status_code == 200
    assert response.get_json() == []


def test_create_returns_201_location_and_the_new_task(client):
    response = add(client, priority="high")
    task = response.get_json()
    assert response.status_code == 201
    assert response.headers["Location"] == f"/api/tasks/{task['id']}"
    assert task["title"] == "Buy milk" and task["done"] is False and task["priority"] == "high"


def test_get_one_and_404(client):
    task_id = add(client).get_json()["id"]
    assert client.get(f"/api/tasks/{task_id}").status_code == 200
    missing = client.get("/api/tasks/999")
    assert missing.status_code == 404
    assert missing.get_json()["error"] == "Not Found"


@pytest.mark.parametrize("body", [None, [], {"done": True}, {"title": "  "}, {"title": 5},
                                  {"title": "x", "priority": "urgent"}, {"title": "x", "done": "yes"}])
def test_bad_input_is_400_with_a_reason(client, body):
    response = client.post("/api/tasks", json=body)
    assert response.status_code == 400
    assert response.get_json()["detail"]


def test_patch_changes_only_what_is_sent(client):
    task_id = add(client, priority="low").get_json()["id"]
    changed = client.patch(f"/api/tasks/{task_id}", json={"done": True}).get_json()
    assert changed["done"] is True and changed["priority"] == "low" and changed["title"] == "Buy milk"


def test_put_needs_every_field(client):
    task_id = add(client).get_json()["id"]
    assert client.put(f"/api/tasks/{task_id}", json={"title": "New"}).status_code == 400
    ok = client.put(f"/api/tasks/{task_id}", json={"title": "New", "done": True, "priority": "high"})
    assert ok.status_code == 200 and ok.get_json()["title"] == "New"


def test_delete_is_204_then_gone(client):
    task_id = add(client).get_json()["id"]
    assert client.delete(f"/api/tasks/{task_id}").status_code == 204
    assert client.get(f"/api/tasks/{task_id}").status_code == 404


def test_filters(client):
    add(client, "a")
    b = add(client, "b", priority="high").get_json()["id"]
    client.patch(f"/api/tasks/{b}", json={"done": True})
    assert [t["title"] for t in client.get("/api/tasks?done=true").get_json()] == ["b"]
    assert [t["title"] for t in client.get("/api/tasks?done=false").get_json()] == ["a"]
    assert [t["title"] for t in client.get("/api/tasks?priority=high").get_json()] == ["b"]
    assert client.get("/api/tasks?done=maybe").status_code == 400


def test_wrong_method_is_405(client):
    assert client.delete("/api/tasks").status_code == 405
