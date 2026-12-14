"""Labs 5.2 to 5.6: a machine learning REST service built with Flask.

REST API (JSON in, JSON out):
  GET  /api/health                     is the service up? how many models? how long running?
  GET  /api/models                     every model, with its inputs, classes and accuracy
  GET  /api/models/<name>              one model
  POST /api/models/<name>/predict      {"features": {...}}  or  {"instances": [{...}, ...]}
  GET  /api/stats                      how many predictions each model has made
Web pages for people:
  GET  /                               the list of models
  GET  /demo/<name>                    a form (or a drawing pad) that calls the API

Run:  python train_models.py           once, to create models/
      python app.py                    (only this computer)
      python app.py --lan              (phones and laptops on your network, too)
On a Linux server, gunicorn runs it instead (see the AWS deployment topic):
      gunicorn --workers 2 --bind 127.0.0.1:8000 app:app
"""
import os
import sys
import time
from collections import Counter

from flask import Flask, abort, jsonify, render_template, request
from werkzeug.exceptions import HTTPException

from model_store import MODELS_DIR, load_models

MAX_INSTANCES = 100                      # largest batch one request may ask for


def create_app(models_dir=None):
    app = Flask(__name__)
    app.json.sort_keys = False
    app.config["MAX_CONTENT_LENGTH"] = 256 * 1024     # refuse bodies over 256 KB (413)
    models = load_models(models_dir or os.environ.get("ML_MODELS_DIR", MODELS_DIR))
    started = time.time()
    counts = Counter()

    # ------------------------------------------------------------ the REST API
    @app.get("/api/health")
    def health():
        return {"status": "ok", "models": len(models),
                "uptime_seconds": round(time.time() - started),
                "server": os.environ.get("SERVER_NAME_LABEL", request.host)}

    @app.get("/api/models")
    def list_models():
        return jsonify([meta for _, meta in models.values()])

    @app.get("/api/models/<name>")
    def get_model(name):
        return model_or_404(name)[1]

    @app.post("/api/models/<name>/predict")
    def predict(name):
        model, meta = model_or_404(name)
        body = request.get_json(silent=True)
        if not isinstance(body, dict) or ("features" in body) == ("instances" in body):
            return bad_request('Send a JSON object with either "features" (one example) '
                               'or "instances" (a list of examples).')
        instances = [body["features"]] if "features" in body else body["instances"]
        if not isinstance(instances, list) or not 1 <= len(instances) <= MAX_INSTANCES:
            return bad_request(f'"instances" must be a list of 1 to {MAX_INSTANCES} examples.')

        rows = []
        for number, instance in enumerate(instances, 1):
            row, problem = to_row(instance, meta["features"])
            if problem:
                where = f"example {number}: " if len(instances) > 1 else ""
                return bad_request(where + problem)
            rows.append(row)

        start = time.perf_counter()
        probabilities = model.predict_proba(rows)
        elapsed_ms = (time.perf_counter() - start) * 1000
        counts[name] += len(rows)

        predictions = []
        for probs in probabilities:
            best = int(probs.argmax())
            predictions.append({
                "label": meta["classes"][best],
                "confidence": round(float(probs[best]), 4),
                "probabilities": {c: round(float(p), 4) for c, p in zip(meta["classes"], probs)},
            })
        return {"model": name, "predictions": predictions, "model_ms": round(elapsed_ms, 2)}

    @app.get("/api/stats")
    def stats():
        return {"predictions": {name: counts[name] for name in models},
                "total": sum(counts.values())}

    # ------------------------------------------------------------ web pages for people
    @app.get("/")
    def index():
        return render_template("index.html", models=[meta for _, meta in models.values()])

    @app.get("/demo/<name>")
    def demo(name):
        meta = model_or_404(name)[1]
        page = "digits.html" if meta["kind"] == "image8x8" else "demo.html"
        return render_template(page, meta=meta)

    # ------------------------------------------------------------ errors and CORS
    @app.errorhandler(HTTPException)
    def json_errors(error):
        if request.path.startswith("/api/"):
            return jsonify(error=error.name, detail=error.description), error.code
        return error

    @app.after_request
    def allow_other_web_pages(response):
        """CORS: let web pages from other sites (a classmate's demo, your portfolio) call the API."""
        if request.path.startswith("/api/"):
            response.headers["Access-Control-Allow-Origin"] = "*"
            response.headers["Access-Control-Allow-Headers"] = "Content-Type"
        return response

    def model_or_404(name):
        if name not in models:
            abort(404, description=f"There is no model '{name}'. "
                                   f"Available: {', '.join(models) or 'none (run train_models.py)'}.")
        return models[name]

    return app


def bad_request(detail):
    return jsonify(error="Bad Request", detail=detail), 400


def to_row(instance, features):
    """Turn one example into the list of numbers the model expects, or explain what is wrong.
    An example is a dict {"petal_length": 4.5, ...}, or a plain list of numbers in feature order."""
    names = [f["name"] for f in features]
    if isinstance(instance, list):
        if len(instance) != len(names):
            return None, f"expected {len(names)} numbers, got {len(instance)}"
        instance = dict(zip(names, instance))
    if not isinstance(instance, dict):
        return None, "each example must be a JSON object or a list of numbers"
    missing = [n for n in names if n not in instance]
    if missing:
        return None, f"missing feature(s): {', '.join(missing[:5])}"
    unknown = [k for k in instance if k not in names]
    if unknown:
        return None, f"unknown feature(s): {', '.join(unknown[:5])}"
    row = []
    for f in features:
        value = instance[f["name"]]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return None, f"{f['name']} must be a number"
        low, high = f["min"], f["max"]
        margin = (high - low) * 0.5           # allow values a little outside the training range
        if not low - margin <= value <= high + margin:
            return None, f"{f['name']}={value} is far outside the range seen in training ({low} to {high})"
        row.append(float(value))
    return row, None


app = create_app()

if __name__ == "__main__":
    if not os.path.isdir(MODELS_DIR):
        sys.exit("No models yet. Run  python train_models.py  first.")
    if "--lan" in sys.argv:
        app.run(host="0.0.0.0", port=5000)
    else:
        app.run(debug=True)
