"""
Day 1 - Testing an ML model like an SDET 🧪
============================================
KEY INSIGHT
    "Model evaluation" in ML is just automated testing with statistical
    assertions. You already know how to do this -- we are reusing pytest,
    fixtures, and quality gates, but pointing them at a model instead of an API.

Run me:
    uv run pytest phase0_foundations/day01_hello_ai -v
"""

import numpy as np
import pytest

from train_iris import load_data, split_data, train_model, evaluate


@pytest.fixture(scope="module")
def trained():
    """Reusable setup -- same idea as fixtures in your automation suites.
    Train once, share across tests (scope='module' = build it a single time).
    """
    X, y, class_names = load_data()
    X_train, X_test, y_train, y_test = split_data(X, y)
    model = train_model(X_train, y_train)
    return model, X_test, y_test, class_names


def test_dataset_contract():
    """Sanity-check the data shape before trusting any model built on it."""
    X, y, class_names = load_data()
    assert X.shape == (150, 4)
    assert y.shape == (150,)
    assert len(class_names) == 3


def test_model_meets_accuracy_bar(trained):
    """Quality gate: the model MUST beat 90% accuracy on unseen data.
    This is your acceptance test -- CI could block a bad model right here."""
    model, X_test, y_test, _ = trained
    accuracy, _ = evaluate(model, X_test, y_test)
    assert accuracy >= 0.90, f"Model too weak: {accuracy:.1%} < 90% bar"


def test_predictions_are_valid(trained):
    """Every prediction must be the right shape and a known class id."""
    model, X_test, y_test, _ = trained
    _, predictions = evaluate(model, X_test, y_test)
    assert predictions.shape == y_test.shape
    assert set(np.unique(predictions)).issubset({0, 1, 2})


def test_model_is_deterministic():
    """Same seed => identical results. Reproducibility is non-negotiable,
    exactly like keeping an automation suite free of flaky tests."""
    X, y, _ = load_data()
    X_train, X_test, y_train, y_test = split_data(X, y)
    acc1, _ = evaluate(train_model(X_train, y_train), X_test, y_test)
    acc2, _ = evaluate(train_model(X_train, y_train), X_test, y_test)
    assert acc1 == acc2
