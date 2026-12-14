"""Lab 5.5: put YOUR OWN machine learning project behind the web service.

This file is a template. It trains a breast-tumor classifier on five of the 30 measurements
in scikit-learn's breast cancer dataset (the same dataset as the course's machine learning
labs), and saves it with save_model(). Copy it and change the four marked parts for your
own project: the data, the feature list, the model, and the title and description.

Run:  python train_my_model.py     then restart app.py: the new model appears by itself.
"""
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

from model_store import save_model

# (1) YOUR DATA: X is a 2-D table (rows = examples, columns = features), y the labels.
data = load_breast_cancer()
columns = ["mean radius", "mean texture", "mean smoothness", "mean concavity", "worst area"]
index = [list(data.feature_names).index(c) for c in columns]
X, y = data.data[:, index], data.target

# (2) YOUR FEATURES: one entry per column of X, in the same order. min, max and default
#     are used to check requests and to draw the demo form.
features = [{"name": c.replace(" ", "_"), "min": round(float(X[:, i].min()), 3),
             "max": round(float(X[:, i].max()), 3), "default": round(float(X[:, i].mean()), 3)}
            for i, c in enumerate(columns)]

# (3) YOUR MODEL: any scikit-learn classifier that has predict_proba().
model = RandomForestClassifier(n_estimators=200, random_state=42)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
model.fit(X_train, y_train)
accuracy = accuracy_score(y_test, model.predict(X_test))
model.fit(X, y)

# (4) YOUR TITLE AND DESCRIPTION: what visitors of your demo page will read.
save_model("tumor", model, "Breast tumor: benign or malignant?",
           "A random forest that classifies a breast tumor as malignant or benign from five "
           "measurements of its cell nuclei (Wisconsin breast cancer dataset). A teaching "
           "example only: not for medical use.",
           features, data.target_names,
           {"accuracy": round(accuracy, 4), "train_size": len(X_train), "test_size": len(X_test)})
print(f"tumor  : accuracy {accuracy:.1%} on {len(X_test)} test tumors. Restart app.py to serve it.")
