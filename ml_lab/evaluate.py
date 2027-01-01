"""Score classifiers in the same way in every lab."""

import pandas as pd
from sklearn.base import BaseEstimator
from sklearn.metrics import (
    average_precision_score,
    f1_score,
    make_scorer,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import StratifiedKFold, cross_validate

from ml_lab.data import Split

SCORING = {
    # A model that never raises an alarm has no precision; report it as 0.
    "precision": make_scorer(precision_score, zero_division=0),
    "recall": "recall",
    "f1": "f1",
    "roc_auc": "roc_auc",
    "average_precision": "average_precision",
}


def cross_validate_model(
    model: BaseEstimator, data: Split, folds: int = 5, seed: int = 42
) -> pd.DataFrame:
    """Mean and spread of each metric, using the training data only."""
    cv = StratifiedKFold(n_splits=folds, shuffle=True, random_state=seed)
    scores = cross_validate(model, data.X_train, data.y_train, cv=cv, scoring=SCORING)
    table = pd.DataFrame({name: scores[f"test_{name}"] for name in SCORING})
    return table.agg(["mean", "std"]).T


def score_on_test(model: BaseEstimator, data: Split) -> pd.Series:
    """Metrics of an already fitted model on the untouched test set."""
    predicted = model.predict(data.X_test)
    probability = model.predict_proba(data.X_test)[:, 1]
    return pd.Series(
        {
            "precision": precision_score(data.y_test, predicted, zero_division=0),
            "recall": recall_score(data.y_test, predicted),
            "f1": f1_score(data.y_test, predicted),
            "roc_auc": roc_auc_score(data.y_test, probability),
            "average_precision": average_precision_score(data.y_test, probability),
        }
    )
