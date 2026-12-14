"""Lab 5.4: automated tests for the ML service (run train_models.py first).

Run (from the ml_service folder):  python -m pytest -v
"""
import pytest

from app import create_app

SETOSA = {"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}
VIRGINICA = [6.3, 3.3, 6.0, 2.5]


@pytest.fixture(scope="module")
def client():
    app = create_app()
    with app.test_client() as client:
        yield client


def predict(client, model, body):
    return client.post(f"/api/models/{model}/predict", json=body)


def test_health(client):
    body = client.get("/api/health").get_json()
    assert body["status"] == "ok" and body["models"] >= 2


def test_model_list_describes_inputs_and_classes(client):
    models = {m["name"]: m for m in client.get("/api/models").get_json()}
    assert models["iris"]["classes"] == ["setosa", "versicolor", "virginica"]
    assert len(models["digits"]["features"]) == 64
    assert models["iris"]["metrics"]["accuracy"] > 0.9


def test_one_prediction_by_name(client):
    result = predict(client, "iris", {"features": SETOSA}).get_json()
    p = result["predictions"][0]
    assert p["label"] == "setosa" and p["confidence"] > 0.8
    assert abs(sum(p["probabilities"].values()) - 1) < 0.01


def test_one_prediction_as_a_list(client):
    assert predict(client, "iris", {"features": VIRGINICA}).get_json()["predictions"][0]["label"] == "virginica"


def test_batch(client):
    result = predict(client, "iris", {"instances": [SETOSA, VIRGINICA]}).get_json()
    assert [p["label"] for p in result["predictions"]] == ["setosa", "virginica"]


def test_a_real_digit_from_the_dataset(client):
    from sklearn.datasets import load_digits
    digits = load_digits()
    result = predict(client, "digits", {"features": digits.data[0].tolist()}).get_json()
    assert result["predictions"][0]["label"] == str(digits.target[0])


@pytest.mark.parametrize("body, reason", [
    (None, "JSON object"),
    ({}, "JSON object"),
    ({"features": [1, 2, 3]}, "expected 4 numbers"),
    ({"features": {"sepal_length": 5.1}}, "missing feature"),
    ({"features": dict(SETOSA, color=1)}, "unknown feature"),
    ({"features": dict(SETOSA, petal_width="wide")}, "must be a number"),
    ({"features": dict(SETOSA, petal_length=99)}, "far outside"),
    ({"instances": []}, "1 to 100"),
])
def test_bad_requests_are_400_with_a_reason(client, body, reason):
    response = predict(client, "iris", body)
    assert response.status_code == 400
    assert reason in response.get_json()["detail"]


def test_unknown_model_is_404_json(client):
    response = predict(client, "nosuchmodel", {"features": SETOSA})
    assert response.status_code == 404 and "Available" in response.get_json()["detail"]


def test_cors_header_lets_other_pages_call_the_api(client):
    assert client.get("/api/models").headers["Access-Control-Allow-Origin"] == "*"


def test_stats_count_predictions(client):
    before = client.get("/api/stats").get_json()["predictions"]["iris"]
    predict(client, "iris", {"instances": [SETOSA, SETOSA, SETOSA]})
    assert client.get("/api/stats").get_json()["predictions"]["iris"] == before + 3


def test_demo_pages_render(client):
    assert b"Iris flower species" in client.get("/").data
    assert client.get("/demo/iris").status_code == 200
    assert b"Draw a digit" in client.get("/demo/digits").data
