"""Test khung module `preprocess` (Tiền – B1): chỉ kiểm import được và đủ tên theo INTERFACES_v1.md §4.

Người sở hữu (Tiền) bổ sung test cho logic khi điền thân hàm.
"""

import pandas as pd
import pytest

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

from src.preprocess.preprocess import (
    make_pipeline,
    iqr_outlier_mask,
)


def test_make_pipeline_with_scaling():
    model = DecisionTreeClassifier()
    pipeline = make_pipeline(model)

    assert isinstance(pipeline, Pipeline)
    assert isinstance(pipeline.named_steps["scale"], StandardScaler)
    assert pipeline.named_steps["model"] is model


def test_make_pipeline_without_scaling():
    model = DecisionTreeClassifier()
    pipeline = make_pipeline(model, scale=False)

    assert isinstance(pipeline, Pipeline)
    assert pipeline.named_steps["scale"] == "passthrough"
    assert pipeline.named_steps["model"] is model


def test_pipeline_fit_predict():
    X = pd.DataFrame({
        "A": [1, 2, 3, 4, 5, 6],
        "B": [10, 20, 30, 40, 50, 60],
    })
    y = pd.Series([0, 0, 0, 1, 1, 1])

    pipeline = make_pipeline(DecisionTreeClassifier(random_state=42))
    pipeline.fit(X, y)

    predictions = pipeline.predict(X)

    assert len(predictions) == len(y)


def test_iqr_outlier_mask():
    X_fit = pd.DataFrame({
        "A": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "B": [10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
    })
    X = pd.DataFrame({
        "A": [2, 5, 100],
        "B": [20, 50, 60],
    })

    result = iqr_outlier_mask(X_fit, X)

    assert isinstance(result, pd.Series)
    assert result.dtype == bool
    assert result.tolist() == [False, False, True]
    assert result.index.equals(X.index)


def test_iqr_uses_only_fit_data():
    X_fit = pd.DataFrame({"A": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]})
    X = pd.DataFrame({"A": [1000]})

    result = iqr_outlier_mask(X_fit, X)

    assert result.iloc[0]


def test_iqr_default_X_is_X_fit():
    X_fit = pd.DataFrame({"A": [1, 2, 3, 4, 5, 6, 7, 8, 9, 100]})

    result = iqr_outlier_mask(X_fit)

    assert len(result) == len(X_fit)
    assert result.iloc[-1]


def test_iqr_invalid_k():
    X_fit = pd.DataFrame({"A": [1, 2, 3, 4, 5]})

    with pytest.raises(ValueError):
        iqr_outlier_mask(X_fit, k=0)


def test_iqr_empty_fit():
    X_fit = pd.DataFrame({"A": []})

    with pytest.raises(ValueError):
        iqr_outlier_mask(X_fit)


def test_iqr_mismatched_columns():
    X_fit = pd.DataFrame({"A": [1, 2, 3, 4, 5]})
    X = pd.DataFrame({"B": [1, 2, 3]})

    with pytest.raises(ValueError):
        iqr_outlier_mask(X_fit, X)
