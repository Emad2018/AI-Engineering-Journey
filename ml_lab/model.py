"""Wrap any scikit-learn classifier with the same preprocessing."""

import pandas as pd
from sklearn.base import BaseEstimator
from sklearn.compose import ColumnTransformer, make_column_selector
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def build_pipeline(estimator: BaseEstimator) -> Pipeline:
    """Impute, scale and encode, then run the estimator."""
    numeric = make_pipeline(
        SimpleImputer(strategy="median", add_indicator=True), StandardScaler()
    )
    categorical = make_pipeline(
        SimpleImputer(strategy="most_frequent"),
        OneHotEncoder(handle_unknown="ignore"),
    )
    preprocess = ColumnTransformer(
        [
            ("numeric", numeric, make_column_selector(dtype_include="number")),
            ("categorical", categorical, make_column_selector(dtype_exclude="number")),
        ]
    )
    return Pipeline([("preprocess", preprocess), ("model", estimator)])


def coefficients(pipeline: Pipeline) -> pd.Series:
    """Weights of a fitted linear model, by feature name."""
    names = pipeline.named_steps["preprocess"].get_feature_names_out()
    weights = pipeline.named_steps["model"].coef_[0]
    return pd.Series(weights, index=names).sort_values()
