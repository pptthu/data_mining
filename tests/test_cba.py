"""Test module `cba` (Tiền – B3): kiểm interface, ranking, database coverage, lift < 1, first vs vote và CV."""
import importlib

import numpy as np
import pandas as pd
import pytest
from sklearn.base import BaseEstimator, ClassifierMixin, clone
from sklearn.exceptions import NotFittedError

from src.cba.cba import CBAClassifier
from src.evaluate.evaluate import cv_evaluate
from src.rules.rules import RULE_COLUMNS

MODULE = "src.cba.cba"
FUNCTIONS = []


# --- Test khung theo INTERFACES_v1.md §4 ---


def test_import_module():
    importlib.import_module(MODULE)
    importlib.import_module("src.cba")


def test_functions_exist():
    mod = importlib.import_module(MODULE)
    for name in FUNCTIONS:
        assert callable(getattr(mod, name, None)), f"thiếu hàm {name}"


def test_package_reexports():
    pkg = importlib.import_module("src.cba")
    for name in ["CBAClassifier"]:
        assert hasattr(pkg, name), f"__init__.py chưa export {name}"


def test_class_CBAClassifier():
    mod = importlib.import_module(MODULE)
    cls = getattr(mod, "CBAClassifier", None)
    assert cls is not None, "thiếu lớp CBAClassifier"
    assert issubclass(cls, BaseEstimator) and issubclass(cls, ClassifierMixin)
    for meth in ["fit", "predict"]:
        assert callable(getattr(cls, meth, None)), f"thiếu phương thức {meth}"


# --- Fixture dữ liệu nhỏ ---


def _make_separable_df():
    rng = np.random.default_rng(42)
    n_per_class = 20
    X = pd.DataFrame({
        "Area": np.concatenate([
            rng.normal(100, 5, n_per_class),
            rng.normal(300, 5, n_per_class),
            rng.normal(500, 5, n_per_class),
        ]),
        "Perimeter": np.concatenate([
            rng.normal(40, 2, n_per_class),
            rng.normal(80, 2, n_per_class),
            rng.normal(120, 2, n_per_class),
        ]),
    })
    y = pd.Series(
        ["SMALL"] * n_per_class + ["MEDIUM"] * n_per_class + ["LARGE"] * n_per_class,
        name="Class",
    )
    return X, y


# --- Test fit / predict / attributes ---


def test_cba_fit_attributes_and_lift_filter():
    X, y = _make_separable_df()
    clf = CBAClassifier(n_bins=3, min_support_in_class=0.5, min_confidence=0.8, max_len=2, predict_mode="first")
    fitted = clf.fit(X, y)

    assert fitted is clf
    assert list(clf.rules_.columns) == RULE_COLUMNS
    assert clf.n_rules_ == len(clf.rules_)
    assert clf.n_rules_ > 0
    assert clf.avg_rule_len_ == pytest.approx(clf.rules_["antecedent"].map(len).mean())
    assert clf.default_class_ in set(y)
    # Toàn bộ luật sau khi tỉa phải có lift >= 1.0
    assert (clf.rules_["lift"] >= 1.0).all()

    # Thứ tự xếp hạng: confidence ↓ -> support ↓ -> len ↑
    confs = clf.rules_["confidence"].to_numpy()
    assert np.all(confs[:-1] >= confs[1:])

    preds = clf.predict(X)
    assert len(preds) == len(X)
    assert (preds == y.to_numpy()).mean() >= 0.95


def test_cba_database_coverage_and_default_class():
    # 5 mẫu đầu (q1): toàn A -> conf=1.0, bị luật cho A phủ
    # 5 mẫu sau (q2): lẫn B (3 mẫu) và C (2 mẫu) -> conf max 0.6 < 0.8, rơi về default B
    X = pd.DataFrame({
        "F1": [1.0, 1.1, 1.2, 1.3, 1.4, 10.0, 10.1, 10.2, 10.3, 10.4],
        "F2": [1.0, 1.1, 1.2, 1.3, 1.4, 5.0, 5.1, 5.2, 5.3, 5.4],
    })
    y = pd.Series(["A", "A", "A", "A", "A", "B", "B", "B", "C", "C"], name="Class")

    clf = CBAClassifier(n_bins=2, min_support_in_class=0.5, min_confidence=0.8, max_len=2, predict_mode="first")
    clf.fit(X, y)

    assert set(clf.rules_["consequent"]) == {"A"}
    assert clf.default_class_ == "B"

    preds = clf.predict(X)
    assert list(preds[:5]) == ["A"] * 5
    assert list(preds[5:]) == ["B"] * 5


def test_cba_empty_rules_falls_back_to_default():
    X, y = _make_separable_df()
    # min_confidence=1.0 và min_support_in_class=1.0, max_len=1 khó thỏa -> nếu rỗng phải trả default_class_
    clf = CBAClassifier(n_bins=5, min_support_in_class=1.0, min_confidence=1.0, max_len=1)
    y_imb = pd.Series(["MAJOR"] * 40 + ["MINOR"] * 20, name="Class")
    clf.fit(X, y_imb)

    if clf.n_rules_ == 0:
        assert clf.avg_rule_len_ == 0.0
        assert clf.default_class_ == "MAJOR"
        assert all(clf.predict(X) == "MAJOR")


def test_cba_vote_mode_differs_from_first_and_tiebreaks():
    X = pd.DataFrame({
        "F1": [1, 1, 1, 2, 2, 2],
        "F2": [10, 10, 10, 20, 20, 20],
    })
    y = pd.Series(["A", "A", "B", "B", "B", "A"], name="Class")

    clf = CBAClassifier(n_bins=2, min_support_in_class=0.5, min_confidence=0.5, max_len=1, predict_mode="vote")
    clf.fit(X, y)

    # Giả lập bộ luật để kiểm chắc chắn cơ chế bỏ phiếu đa số vs luật đầu tiên khớp:
    # Luật 0 (hạng cao nhất): F1=q1 -> B
    # Luật 1: F2=q1 -> A
    # Luật 2: F1=q1 & F2=q1 -> A
    # Với mẫu (F1=q1, F2=q1): first chọn B, vote chọn A (2 phiếu vs 1 phiếu).
    clf._compiled_rules_ = [
        (("F1=q1",), "B"),
        (("F2=q1",), "A"),
        (("F1=q1", "F2=q1"), "A"),
    ]
    sample = X.iloc[[0]]

    clf.predict_mode = "first"
    assert clf.predict(sample)[0] == "B"

    clf.predict_mode = "vote"
    assert clf.predict(sample)[0] == "A"

    # Kiểm tie-break: 1 phiếu B (hạng 0) vs 1 phiếu A (hạng 1) -> ưu tiên hạng cao hơn (B)
    clf._compiled_rules_ = [
        (("F1=q1",), "B"),
        (("F2=q1",), "A"),
    ]
    assert clf.predict(sample)[0] == "B"


def test_cba_vote_fallback_and_unseen_item():
    X, y = _make_separable_df()
    clf = CBAClassifier(n_bins=3, min_support_in_class=0.5, min_confidence=0.8, max_len=1, predict_mode="vote")
    clf.fit(X, y)

    # Luật chứa item chưa từng xuất hiện khi transform -> bỏ qua an toàn, rơi về default_class_
    clf._compiled_rules_ = [(("Area=q99",), "SMALL")]
    preds = clf.predict(X.iloc[:3])
    assert list(preds) == [clf.default_class_] * 3


def test_cba_clone_and_cv_evaluate_integration():
    X, y = _make_separable_df()
    # Đổi index không bắt đầu từ 0 để kiểm chống lỗi lệch index trong CV
    X.index = np.arange(1000, 1000 + len(X))
    y.index = X.index

    base = CBAClassifier(n_bins=3, min_support_in_class=0.5, min_confidence=0.6, max_len=2, predict_mode="first")
    cloned = clone(base)
    assert cloned.get_params() == base.get_params()

    folds = cv_evaluate(base, X, y)
    assert len(folds) == 10
    assert folds["macro_f1"].mean() >= 0.90
    # Estimator gốc không bị fit bởi cv_evaluate
    assert not hasattr(base, "rules_")


def test_cba_validation_errors():
    X, y = _make_separable_df()
    clf = CBAClassifier()

    with pytest.raises(NotFittedError):
        clf.predict(X)

    with pytest.raises(ValueError):
        CBAClassifier(predict_mode="invalid").fit(X, y)

    with pytest.raises(TypeError):
        CBAClassifier().fit([[1, 2], [3, 4]], y.iloc[:2])

    with pytest.raises(ValueError):
        CBAClassifier().fit(X, y.iloc[:5])

    with pytest.raises(ValueError):
        CBAClassifier().fit(pd.DataFrame({"Area": []}), pd.Series([], dtype=str))

    X_nan = X.copy()
    X_nan.iloc[0, 0] = np.nan
    with pytest.raises(ValueError):
        CBAClassifier().fit(X_nan, y)
