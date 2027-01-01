"""Load, clean and split tabular data for binary classification."""

from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

# Physically possible values of each sensor. Anything outside is a measurement error.
SENSOR_RANGES = {
    "coolant_temp_c": (-40.0, 150.0),
    "oil_pressure_bar": (0.0, 10.0),
    "vibration_g": (0.0, 20.0),
    "battery_voltage_v": (6.0, 18.0),
}


@dataclass(frozen=True)
class Split:
    """Train and test parts of one dataset."""

    X_train: pd.DataFrame
    X_test: pd.DataFrame
    y_train: pd.Series
    y_test: pd.Series


def make_sensor_fault_data(n_rows: int = 3000, seed: int = 42) -> pd.DataFrame:
    """Create SYNTHETIC engine sensor data with realistic defects.

    The defects are missing values, impossible readings and duplicated rows.
    """
    if n_rows < 100:
        raise ValueError("n_rows must be at least 100")
    rng = np.random.default_rng(seed)
    frame = pd.DataFrame(
        {
            "coolant_temp_c": rng.normal(90, 8, n_rows),
            "oil_pressure_bar": rng.normal(3.5, 0.6, n_rows),
            "vibration_g": rng.gamma(4.0, 0.25, n_rows),
            "battery_voltage_v": rng.normal(13.8, 0.4, n_rows),
            "engine_variant": rng.choice(["petrol", "diesel", "hybrid"], n_rows),
        }
    )
    # Hidden rule: hot, low oil pressure and strong vibration raise the fault risk.
    score = (
        -3.5
        + 1.3 * (frame["coolant_temp_c"] - 90) / 8
        - 1.5 * (frame["oil_pressure_bar"] - 3.5) / 0.6
        + 1.4 * (frame["vibration_g"] - 1.0) / 0.5
        + 0.5 * (frame["engine_variant"] == "diesel")
    )
    frame["fault"] = rng.binomial(1, 1 / (1 + np.exp(-score)))

    for column in ("oil_pressure_bar", "vibration_g"):
        frame.loc[rng.random(n_rows) < 0.04, column] = np.nan
    # A disconnected temperature sensor often reports an extreme constant.
    frame.loc[rng.random(n_rows) < 0.01, "coolant_temp_c"] = 999.0
    duplicates = frame.sample(frac=0.02, random_state=seed)
    return pd.concat([frame, duplicates], ignore_index=True)


def load_csv(path: str | Path, target: str) -> pd.DataFrame:
    """Read a CSV file and check that the target column exists."""
    frame = pd.read_csv(path)
    if target not in frame.columns:
        raise ValueError(f"target column {target!r} not found in {path}")
    return frame


def quality_report(frame: pd.DataFrame) -> pd.DataFrame:
    """Summarise type, missing values and range of every column."""
    numeric = frame.select_dtypes("number")
    return pd.DataFrame(
        {
            "dtype": frame.dtypes.astype(str),
            "missing_%": (frame.isna().mean() * 100).round(1),
            "unique": frame.nunique(),
            "min": numeric.min(),
            "max": numeric.max(),
        }
    ).reindex(frame.columns)


def clean(
    frame: pd.DataFrame,
    target: str,
    valid_ranges: dict[str, tuple[float, float]] | None = None,
) -> pd.DataFrame:
    """Apply fixed rules that learn nothing from the data, so no leakage.

    Removes duplicated rows and rows without a label. Impossible values
    become missing; the model pipeline fills them later from training data.
    """
    cleaned = frame.drop_duplicates().dropna(subset=[target]).copy()
    for column, (low, high) in (valid_ranges or {}).items():
        invalid = ~cleaned[column].between(low, high)
        cleaned.loc[invalid, column] = np.nan
    return cleaned.reset_index(drop=True)


def split(
    frame: pd.DataFrame, target: str, test_size: float = 0.2, seed: int = 42
) -> Split:
    """Stratified split, so both parts keep the same share of each class."""
    features = frame.drop(columns=target)
    labels = frame[target]
    parts = train_test_split(
        features, labels, test_size=test_size, stratify=labels, random_state=seed
    )
    return Split(*parts)
