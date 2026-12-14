"""Lab 5.1: train the two demo models and save them into models/.

  iris     which kind of iris flower, from 4 measurements    (LogisticRegression)
  digits   which digit 0-9, from an 8 x 8 picture            (a small neural network)

Run once (it takes a few seconds):  python train_models.py
"""
from sklearn.datasets import load_digits, load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from model_store import save_model


def train_and_score(model, X, y):
    """Hold back 20% of the data, train on the rest, and measure accuracy on the 20%."""
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42,
                                                        stratify=y)
    model.fit(X_train, y_train)
    accuracy = accuracy_score(y_test, model.predict(X_test))
    model.fit(X, y)                    # then use ALL the data for the model we deploy
    return {"accuracy": round(accuracy, 4), "train_size": len(X_train), "test_size": len(X_test)}


# ---- iris: 150 flowers, 4 measurements each, 3 species
iris = load_iris()
names = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
features = [{"name": n, "min": float(iris.data[:, i].min()), "max": float(iris.data[:, i].max()),
             "default": round(float(iris.data[:, i].mean()), 1), "unit": "cm"}
            for i, n in enumerate(names)]
model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
metrics = train_and_score(model, iris.data, iris.target)
save_model("iris", model, "Iris flower species",
           "Predicts the species of an iris flower (setosa, versicolor or virginica) "
           "from the length and width of its sepals and petals.",
           features, iris.target_names, metrics)
print(f"iris   : accuracy {metrics['accuracy']:.1%} on {metrics['test_size']} test flowers")

# ---- digits: 1,797 handwritten digits, each an 8 x 8 grid of gray levels 0 (white) to 16 (black)
digits = load_digits()
features = [{"name": f"pixel_{r}_{c}", "min": 0, "max": 16, "default": 0}
            for r in range(8) for c in range(8)]
model = make_pipeline(StandardScaler(),
                      MLPClassifier(hidden_layer_sizes=(128,), max_iter=600, random_state=42))
metrics = train_and_score(model, digits.data, digits.target)
save_model("digits", model, "Handwritten digit",
           "Recognizes a handwritten digit 0-9 drawn on an 8 x 8 grid "
           "(64 gray levels from 0 = white to 16 = black).",
           features, digits.target_names, metrics, kind="image8x8")
print(f"digits : accuracy {metrics['accuracy']:.1%} on {metrics['test_size']} test digits")
