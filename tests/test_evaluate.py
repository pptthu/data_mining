"""Test module `evaluate` (Toàn – A1).

Phần đầu: kiểm import được và đủ tên theo INTERFACES_v1.md §4 (khung của Thư, giữ nguyên).
Phần sau: kiểm logic. Không dùng dữ liệu giả: đáp án lấy từ ví dụ số trong slide Ch4 s59
(bảng cancer) và bộ dữ liệu thật nhỏ `load_iris` của scikit-learn.
"""
import importlib

import numpy as np
import pandas as pd
import pytest
from sklearn.datasets import load_iris
from sklearn.exceptions import NotFittedError
from sklearn.model_selection import StratifiedKFold
from sklearn.tree import DecisionTreeClassifier
from sklearn.utils.validation import check_is_fitted

MODULE = "src.evaluate.evaluate"
FUNCTIONS = ['cv_splitter', 'compute_metrics', 'cv_evaluate', 'summarize_cv']


def test_import_module():
    importlib.import_module(MODULE)
    importlib.import_module("src.evaluate")


def test_functions_exist():
    mod = importlib.import_module(MODULE)
    for name in FUNCTIONS:
        assert callable(getattr(mod, name, None)), f"thiếu hàm {name}"


def test_package_reexports():
    pkg = importlib.import_module("src.evaluate")
    for name in ['cv_splitter', 'compute_metrics', 'cv_evaluate', 'summarize_cv']:
        assert hasattr(pkg, name), f"__init__.py chưa export {name}"


# ---------------------------------------------------------------- logic (A1)

from src.config import N_FOLDS, SEED  # noqa: E402
from src.evaluate.evaluate import (  # noqa: E402
    compute_metrics,
    cv_evaluate,
    cv_splitter,
    summarize_cv,
)

FOLD_COLUMNS = ["fold", "n_train", "n_val", "macro_f1", "accuracy", "time_s"]


@pytest.fixture(scope="module")
def iris():
    data = load_iris(as_frame=True)
    X = data.data
    y = data.target.map(dict(enumerate(data.target_names))).rename("Class")
    return X, y


@pytest.fixture(scope="module")
def slide_cancer():
    """Bảng nhầm lẫn ở slide Ch4 s59: TP=90, FN=210, FP=140, TN=9560."""
    y_true = ["yes"] * 90 + ["yes"] * 210 + ["no"] * 140 + ["no"] * 9560
    y_pred = ["yes"] * 90 + ["no"] * 210 + ["yes"] * 140 + ["no"] * 9560
    return pd.Series(y_true), pd.Series(y_pred)


def test_cv_splitter_defaults():
    cv = cv_splitter()
    assert isinstance(cv, StratifiedKFold)
    assert cv.get_n_splits() == N_FOLDS
    assert cv.shuffle is True
    assert cv.random_state == SEED


def test_cv_splitter_is_stratified(iris):
    X, y = iris
    for _, val_idx in cv_splitter().split(X, y):
        # iris có 50 mẫu mỗi lớp, 10 fold → mỗi fold val có đúng 5 mẫu mỗi lớp
        assert y.iloc[val_idx].value_counts().tolist() == [5, 5, 5]


def test_compute_metrics_matches_slide(slide_cancer):
    y_true, y_pred = slide_cancer
    m = compute_metrics(y_true, y_pred)
    assert m["accuracy"] == pytest.approx(0.965)                          # slide: 96,50%
    assert m["per_class"].loc["yes", "precision"] == pytest.approx(90 / 230)  # 39,13%
    assert m["per_class"].loc["yes", "recall"] == pytest.approx(0.30)        # 30,00%
    assert m["per_class"].loc["yes", "f1"] == pytest.approx(0.3396, abs=1e-4)  # 33,96%
    assert m["per_class"].loc["yes", "support"] == 300
    # Macro-F1 = trung bình F1 hai lớp [Tự tính: F1(no) = 2·9560 / (2·9560 + 140 + 210)]
    f1_no = 2 * 9560 / (2 * 9560 + 140 + 210)
    assert m["macro_f1"] == pytest.approx((180 / 530 + f1_no) / 2)


def test_compute_metrics_confusion_has_class_names(slide_cancer):
    y_true, y_pred = slide_cancer
    cm = compute_metrics(y_true, y_pred)["confusion"]
    assert isinstance(cm, pd.DataFrame)
    assert cm.loc["yes", "yes"] == 90   # TP (hàng = thật, cột = dự đoán)
    assert cm.loc["yes", "no"] == 210   # FN
    assert cm.loc["no", "yes"] == 140   # FP
    assert cm.loc["no", "no"] == 9560   # TN


def test_cv_evaluate_shape_and_counts(iris):
    X, y = iris
    folds = cv_evaluate(DecisionTreeClassifier(random_state=SEED), X, y)
    assert list(folds.columns) == FOLD_COLUMNS
    assert len(folds) == N_FOLDS
    assert (folds["n_train"] + folds["n_val"] == len(X)).all()
    assert folds["n_val"].sum() == len(X)
    assert folds["macro_f1"].between(0, 1).all()
    assert (folds["time_s"] >= 0).all()


def test_cv_evaluate_is_reproducible(iris):
    X, y = iris
    est = DecisionTreeClassifier(random_state=SEED)
    a = cv_evaluate(est, X, y).drop(columns="time_s")
    b = cv_evaluate(est, X, y).drop(columns="time_s")
    pd.testing.assert_frame_equal(a, b)


def test_cv_evaluate_does_not_fit_original(iris):
    X, y = iris
    est = DecisionTreeClassifier(random_state=SEED)
    cv_evaluate(est, X, y)
    with pytest.raises(NotFittedError):
        check_is_fitted(est)


def test_cv_evaluate_passes_fit_params_per_fold(iris):
    X, y = iris
    seen = []

    def fit_params_fn(y_train):
        seen.append(len(y_train))
        return {"sample_weight": np.ones(len(y_train))}

    folds = cv_evaluate(DecisionTreeClassifier(random_state=SEED), X, y, fit_params_fn=fit_params_fn)
    assert seen == folds["n_train"].tolist()


def test_cv_evaluate_writes_run_dir(iris, tmp_path):
    X, y = iris
    folds = cv_evaluate(DecisionTreeClassifier(random_state=SEED), X, y, run_dir=tmp_path)
    saved = pd.read_csv(tmp_path / "folds.csv")
    pd.testing.assert_frame_equal(saved.drop(columns="time_s"), folds.drop(columns="time_s"))

    oof = pd.read_csv(tmp_path / "oof_pred.csv")
    assert list(oof.columns) == ["row", "fold", "y_true", "y_pred"]
    assert sorted(oof["row"]) == sorted(X.index)          # mỗi dòng xuất hiện đúng 1 lần
    assert (oof.set_index("row")["y_true"].sort_index() == y.sort_index()).all()
    # Macro-F1 tính lại từ oof của từng fold phải khớp bảng folds
    for k, part in oof.groupby("fold"):
        f1 = compute_metrics(part["y_true"], part["y_pred"])["macro_f1"]
        assert f1 == pytest.approx(folds.loc[folds["fold"] == k, "macro_f1"].item())


def test_summarize_cv_mean_std():
    folds = pd.DataFrame({
        "fold": [0, 1, 2],
        "n_train": [10, 10, 10],
        "n_val": [5, 5, 5],
        "macro_f1": [0.8, 0.9, 1.0],
        "accuracy": [0.7, 0.8, 0.9],
        "time_s": [1.0, 2.0, 3.0],
    })
    s = summarize_cv(folds)
    assert s["macro_f1"]["mean"] == pytest.approx(0.9)
    assert s["macro_f1"]["std"] == pytest.approx(0.1)      # ddof=1
    assert s["accuracy"]["mean"] == pytest.approx(0.8)
    assert s["time_s"]["mean"] == pytest.approx(2.0)
    assert "fold" not in s and "n_train" not in s
