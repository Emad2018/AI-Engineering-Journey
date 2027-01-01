"""Charts shared by the labs. Each function answers one question."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from matplotlib.figure import Figure
from sklearn.base import BaseEstimator
from sklearn.metrics import (
    ConfusionMatrixDisplay,
    PrecisionRecallDisplay,
    RocCurveDisplay,
)

from ml_lab.data import Split


def class_balance(labels: pd.Series) -> Figure:
    """How rare is each class?"""
    figure, axis = plt.subplots(figsize=(5, 3))
    counts = labels.value_counts().sort_index()
    bars = axis.bar(counts.index.astype(str), counts.to_numpy())
    axis.bar_label(bars)
    axis.set(title="Rows per class", xlabel=str(labels.name), ylabel="rows")
    figure.tight_layout()
    return figure


def feature_by_class(frame: pd.DataFrame, target: str) -> Figure:
    """Which numeric features separate the classes?"""
    columns = frame.drop(columns=target).select_dtypes("number").columns
    figure, axes = plt.subplots(1, len(columns), figsize=(3.5 * len(columns), 3))
    for axis, column in zip(axes.ravel() if len(columns) > 1 else [axes], columns):
        sns.kdeplot(
            frame, x=column, hue=target, common_norm=False,
            fill=True, palette="colorblind", ax=axis,
        )
    figure.tight_layout()
    return figure


def correlations(frame: pd.DataFrame) -> Figure:
    """Which numeric columns move together?"""
    figure, axis = plt.subplots(figsize=(6, 4.5))
    sns.heatmap(
        frame.corr(numeric_only=True), annot=True, fmt=".2f",
        cmap="vlag", vmin=-1, vmax=1, ax=axis,
    )
    axis.set_title("Correlation between numeric columns")
    figure.tight_layout()
    return figure


def evaluation_report(model: BaseEstimator, data: Split) -> Figure:
    """What kind of mistakes does the model make on the test set?"""
    figure, axes = plt.subplots(1, 3, figsize=(15, 4))
    ConfusionMatrixDisplay.from_estimator(
        model, data.X_test, data.y_test, ax=axes[0], colorbar=False
    )
    RocCurveDisplay.from_estimator(model, data.X_test, data.y_test, ax=axes[1])
    PrecisionRecallDisplay.from_estimator(model, data.X_test, data.y_test, ax=axes[2])
    for axis, title in zip(axes, ("Confusion matrix", "ROC", "Precision-recall")):
        axis.set_title(title)
    figure.tight_layout()
    return figure
