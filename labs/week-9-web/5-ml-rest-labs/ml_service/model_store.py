"""Lab 5.1: save a trained model WITH a description of how to call it, and load it back.

Every model lives in its own folder under models/:
    models/iris/model.joblib     the trained scikit-learn estimator (pickled by joblib)
    models/iris/meta.json        what the web service needs to know: inputs, classes, accuracy

The web service never needs to know how a model was trained. It reads meta.json to check
the input and to draw a demo form, and it calls model.predict_proba() to answer.
"""
import json
from datetime import datetime, timezone
from pathlib import Path

import joblib
import sklearn

MODELS_DIR = Path(__file__).resolve().parent / "models"


def save_model(name, model, title, description, features, classes, metrics, kind="tabular"):
    """Save a fitted classifier and its meta.json.

    features: a list of dicts, one per input column, in the order the model expects them:
              {"name": "petal_length", "min": 1.0, "max": 6.9, "default": 4.3, "unit": "cm"}
    classes:  the names of the classes, in the order of model.classes_
    metrics:  for example {"accuracy": 0.97, "train_size": 120, "test_size": 30}
    kind:     "tabular" (a form with one box per feature) or "image8x8" (a drawing pad)
    """
    folder = MODELS_DIR / name
    folder.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, folder / "model.joblib")
    meta = {
        "name": name, "title": title, "description": description, "kind": kind,
        "features": features, "classes": [str(c) for c in classes], "metrics": metrics,
        "trained_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "sklearn_version": sklearn.__version__,
    }
    (folder / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return folder


def load_models(models_dir=MODELS_DIR):
    """Return {name: (model, meta)} for every folder in models_dir that has both files."""
    found = {}
    for meta_file in sorted(Path(models_dir).glob("*/meta.json")):
        model_file = meta_file.parent / "model.joblib"
        if model_file.exists():
            meta = json.loads(meta_file.read_text(encoding="utf-8"))
            found[meta["name"]] = (joblib.load(model_file), meta)
    return found
