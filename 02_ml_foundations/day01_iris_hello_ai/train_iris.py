"""
Day 1 - Hello, AI 👋
=====================
Your very first machine-learning model, explained for an SDET.

BIG IDEA
    Traditional programming:  data + RULES   -> answers   (you write the rules)
    Machine learning:         data + ANSWERS -> RULES      (the model learns them)

You are used to hand-writing logic. In ML the algorithm *learns* the logic from
labeled examples. Your job shifts from "write the rules" to "curate data +
evaluate the result" -- which is basically QA for intelligence.

TASK
    Classify iris flowers into 3 species from 4 measurements
    (sepal length, sepal width, petal length, petal width).
    Iris is the "hello world" of ML.

Run me:
    uv run python phase0_foundations/day01_hello_ai/train_iris.py
"""

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# A fixed seed makes every run reproducible -> deterministic, non-flaky tests.
RANDOM_STATE = 42


def load_data():
    """Load the Iris dataset.

    X = features, shape (150, 4): 150 flowers, 4 measurements each.
    y = labels,   shape (150,):   species id (0, 1, or 2) per flower.
    """
    iris = load_iris()
    class_names = [str(name) for name in iris.target_names]
    return iris.data, iris.target, class_names


def split_data(X, y, test_size=0.2):
    """Hold out unseen data for honest evaluation.

    SDET analogy: never validate on the data the model trained on -- that is
    like testing a feature with the exact examples copied from its own spec.
    We keep 20% of flowers unseen. `stratify=y` keeps class balance equal
    across train and test splits.
    """
    return train_test_split(
        X, y, test_size=test_size, random_state=RANDOM_STATE, stratify=y
    )


def train_model(X_train, y_train):
    """Fit a Logistic Regression classifier.

    `.fit()` is the learning step: the model tunes internal weights to map
    measurements -> species. Think of it as auto-deriving the if/else rules
    you would otherwise write by hand.
    """
    model = LogisticRegression(max_iter=200, random_state=RANDOM_STATE)
    model.fit(X_train, y_train)
    return model


def evaluate(model, X_test, y_test):
    """Score the model on unseen data. Returns (accuracy, predictions)."""
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    return accuracy, predictions


def main():
    X, y, class_names = load_data()
    print(
        f"Dataset: {X.shape[0]} samples, {X.shape[1]} features, "
        f"{len(class_names)} classes -> {list(class_names)}"
    )

    X_train, X_test, y_train, y_test = split_data(X, y)
    print(f"Training on {len(X_train)} flowers, testing on {len(X_test)} unseen flowers.\n")

    model = train_model(X_train, y_train)
    accuracy, predictions = evaluate(model, X_test, y_test)

    print(f"✅ Accuracy on unseen data: {accuracy:.1%}\n")
    print("Per-class report (precision & recall -- the SAME metrics you use in QA):")
    print(classification_report(y_test, predictions, target_names=class_names))
    print("Confusion matrix (rows = actual, cols = predicted):")
    print(confusion_matrix(y_test, predictions))

    # Predict a brand-new flower the model has never seen (measurements in cm):
    sample = [[5.1, 3.5, 1.4, 0.2]]
    prediction = model.predict(sample)[0]
    print(f"\n🌸 New flower {sample[0]} -> predicted species: {class_names[prediction]}")


if __name__ == "__main__":
    main()
