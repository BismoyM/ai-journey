"""
Day 1 - Seeing what the model sees 👀
=====================================
Pictures make ML click. This script saves 3 images into ./visuals so you can
literally look at how the computer tells the flowers apart.

Run me:
    uv run python phase0_foundations/day01_hello_ai/visualize_iris.py
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # save images to files instead of opening a window
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import ConfusionMatrixDisplay
from sklearn.inspection import DecisionBoundaryDisplay
from sklearn.model_selection import train_test_split

RANDOM_STATE = 42
OUT_DIR = Path(__file__).parent / "visuals"
OUT_DIR.mkdir(exist_ok=True)

# One colour per species (colour-blind friendly)
COLORS = ["#1b9e77", "#d95f02", "#7570b3"]


def plot_scatter(X, y, names):
    """Picture 1: every flower is a dot. If species form separate clumps,
    a model can learn to draw borders between them."""
    fig, ax = plt.subplots(figsize=(7, 5))
    for cls in range(3):
        mask = y == cls
        # Feature 2 = petal length, Feature 3 = petal width (the telling ones)
        ax.scatter(X[mask, 2], X[mask, 3], c=COLORS[cls], label=names[cls],
                   edgecolor="white", s=60)
    ax.set_xlabel("Petal length (cm)")
    ax.set_ylabel("Petal width (cm)")
    ax.set_title("Iris flowers: each dot is one flower")
    ax.legend(title="Species")
    fig.tight_layout()
    path = OUT_DIR / "01_iris_scatter.png"
    fig.savefig(path, dpi=120)
    plt.close(fig)
    return path


def plot_confusion(X, y, names):
    """Picture 2: the model's report card -- where it was right vs wrong."""
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_STATE, stratify=y)
    model = LogisticRegression(max_iter=200, random_state=RANDOM_STATE).fit(X_train, y_train)
    fig, ax = plt.subplots(figsize=(6, 5))
    ConfusionMatrixDisplay.from_estimator(
        model, X_test, y_test, display_labels=names, cmap="Blues", ax=ax, colorbar=False)
    ax.set_title("Confusion matrix (diagonal = correct)")
    fig.tight_layout()
    path = OUT_DIR / "02_confusion_matrix.png"
    fig.savefig(path, dpi=120)
    plt.close(fig)
    return path


def plot_decision_boundary(X, y, names):
    """Picture 3: the invisible borders the model learned. Coloured regions =
    the model's decision, dots = real flowers. The 'learned rules' made visible."""
    X2 = X[:, [2, 3]]  # petal length & width only, so we can draw it in 2D
    model = LogisticRegression(max_iter=200, random_state=RANDOM_STATE).fit(X2, y)
    fig, ax = plt.subplots(figsize=(7, 5))
    DecisionBoundaryDisplay.from_estimator(
        model, X2, response_method="predict", alpha=0.3, ax=ax,
        xlabel="Petal length (cm)", ylabel="Petal width (cm)")
    for cls in range(3):
        mask = y == cls
        ax.scatter(X2[mask, 0], X2[mask, 1], c=COLORS[cls], label=names[cls],
                   edgecolor="white", s=55)
    ax.set_title("The borders the model learned")
    ax.legend(title="Species")
    fig.tight_layout()
    path = OUT_DIR / "03_decision_boundary.png"
    fig.savefig(path, dpi=120)
    plt.close(fig)
    return path


def main():
    iris = load_iris()
    X, y = iris.data, iris.target
    names = [str(n) for n in iris.target_names]
    paths = [
        plot_scatter(X, y, names),
        plot_confusion(X, y, names),
        plot_decision_boundary(X, y, names),
    ]
    print("Saved visuals:")
    for p in paths:
        print(f"  - {p}")


if __name__ == "__main__":
    main()
