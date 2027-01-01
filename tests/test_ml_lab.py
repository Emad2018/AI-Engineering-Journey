import numpy as np
import pandas as pd
import pytest
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression

from ml_lab import data, evaluate, model


@pytest.fixture(scope="module")
def split_data() -> data.Split:
    raw = data.make_sensor_fault_data(n_rows=600)
    cleaned = data.clean(raw, "fault", data.SENSOR_RANGES)
    return data.split(cleaned, "fault")


def test_clean_removes_duplicates_unlabelled_rows_and_impossible_values() -> None:
    frame = pd.DataFrame({"temp": [90.0, 90.0, 999.0, 80.0], "fault": [0, 0, 1, np.nan]})
    cleaned = data.clean(frame, "fault", {"temp": (-40.0, 150.0)})
    assert len(cleaned) == 2
    assert cleaned["temp"].isna().sum() == 1


def test_split_keeps_class_share(split_data: data.Split) -> None:
    assert split_data.y_train.mean() == pytest.approx(split_data.y_test.mean(), abs=0.02)


@pytest.mark.parametrize(
    "estimator",
    [LogisticRegression(), RandomForestClassifier(n_estimators=20, random_state=0)],
)
def test_same_pipeline_accepts_any_classifier(split_data: data.Split, estimator) -> None:
    pipeline = model.build_pipeline(estimator).fit(split_data.X_train, split_data.y_train)
    assert evaluate.score_on_test(pipeline, split_data)["roc_auc"] > 0.7


def test_unknown_category_does_not_crash(split_data: data.Split) -> None:
    pipeline = model.build_pipeline(LogisticRegression())
    pipeline.fit(split_data.X_train, split_data.y_train)
    row = split_data.X_test.head(1).assign(engine_variant="hydrogen")
    assert pipeline.predict(row).shape == (1,)


def test_load_csv_rejects_missing_target(tmp_path) -> None:
    path = tmp_path / "data.csv"
    path.write_text("a,b\n1,2\n")
    with pytest.raises(ValueError, match="target"):
        data.load_csv(path, "fault")


def test_too_few_rows_is_rejected() -> None:
    with pytest.raises(ValueError):
        data.make_sensor_fault_data(n_rows=10)
