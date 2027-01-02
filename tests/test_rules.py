"""Test module `rules` (Tiền – B2): kiểm interface và toàn bộ logic rời rạc hóa, Apriori, chỉ số luật."""
import importlib

import numpy as np
import pandas as pd
import pytest
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.exceptions import NotFittedError

from src.rules.rules import (
    RULE_COLUMNS,
    QuantileDiscretizer,
    mine_class_rules,
    score_rules,
    to_onehot,
)

MODULE = "src.rules.rules"
FUNCTIONS = ["to_onehot", "mine_class_rules", "score_rules"]


# --- Test khung theo INTERFACES_v1.md §4 ---


def test_import_module():
    importlib.import_module(MODULE)
    importlib.import_module("src.rules")


def test_functions_exist():
    mod = importlib.import_module(MODULE)
    for name in FUNCTIONS:
        assert callable(getattr(mod, name, None)), f"thiếu hàm {name}"


def test_package_reexports():
    pkg = importlib.import_module("src.rules")
    for name in ["to_onehot", "mine_class_rules", "score_rules", "QuantileDiscretizer"]:
        assert hasattr(pkg, name), f"__init__.py chưa export {name}"


def test_class_QuantileDiscretizer():
    mod = importlib.import_module(MODULE)
    cls = getattr(mod, "QuantileDiscretizer", None)
    assert cls is not None, "thiếu lớp QuantileDiscretizer"
    assert issubclass(cls, BaseEstimator) and issubclass(cls, TransformerMixin)
    for meth in ["fit", "transform"]:
        assert callable(getattr(cls, meth, None)), f"thiếu phương thức {meth}"


# --- Test QuantileDiscretizer ---


def test_quantile_discretizer_3_and_5_bins():
    X = pd.DataFrame(
        {"Area": np.arange(1, 11, dtype=float), "Extent": np.linspace(0.0, 1.0, 10)},
        index=[f"r{i}" for i in range(10)],
    )

    disc3 = QuantileDiscretizer(n_bins=3).fit(X)
    out3 = disc3.transform(X)
    assert out3.shape == X.shape
    assert list(out3.columns) == ["Area", "Extent"]
    assert list(out3.index) == list(X.index)
    assert set(out3["Area"].unique()) == {"Area=q1", "Area=q2", "Area=q3"}

    disc5 = QuantileDiscretizer(n_bins=5).fit(X)
    out5 = disc5.transform(X)
    assert set(out5["Area"].unique()) == {f"Area=q{i}" for i in range(1, 6)}


def test_quantile_discretizer_no_leakage_and_clipping():
    X_train = pd.DataFrame({"Area": [10.0, 20.0, 30.0, 40.0, 50.0, 60.0]})
    disc = QuantileDiscretizer(n_bins=3).fit(X_train)
    edges_before = disc.bin_edges_["Area"].copy()

    X_val = pd.DataFrame({"Area": [-1000.0, 10.0, 35.0, 999999.0]}, index=[100, 101, 102, 103])
    out = disc.transform(X_val)

    np.testing.assert_array_equal(disc.bin_edges_["Area"], edges_before)
    assert list(out.index) == [100, 101, 102, 103]
    assert out.loc[100, "Area"] == "Area=q1"
    assert out.loc[103, "Area"] == "Area=q3"


def test_quantile_discretizer_duplicate_edges_and_constant_col():
    X = pd.DataFrame({
        "Tied": [1, 1, 1, 1, 1, 2, 2, 2, 3, 3],
        "Const": [5.0] * 10,
    })
    disc = QuantileDiscretizer(n_bins=5).fit(X)
    out = disc.transform(X)

    assert disc.n_bins_per_col_["Const"] == 1
    assert set(out["Const"].unique()) == {"Const=q1"}
    assert disc.n_bins_per_col_["Tied"] < 5
    assert out["Tied"].isna().sum() == 0


def test_quantile_discretizer_errors():
    X = pd.DataFrame({"Area": [1.0, 2.0, 3.0]})
    disc = QuantileDiscretizer(n_bins=3)

    with pytest.raises(NotFittedError):
        disc.transform(X)

    with pytest.raises(ValueError):
        QuantileDiscretizer(n_bins=1).fit(X)

    with pytest.raises(ValueError):
        QuantileDiscretizer(n_bins=True).fit(X)

    with pytest.raises(TypeError):
        QuantileDiscretizer(n_bins=3).fit([[1, 2], [3, 4]])

    with pytest.raises(ValueError):
        QuantileDiscretizer(n_bins=3).fit(pd.DataFrame({"Area": []}))

    with pytest.raises(ValueError):
        QuantileDiscretizer(n_bins=3).fit(pd.DataFrame({"Area": [1.0, np.nan, 3.0]}))

    fitted = QuantileDiscretizer(n_bins=3).fit(X)
    with pytest.raises(ValueError):
        fitted.transform(pd.DataFrame({"Other": [1.0, 2.0]}))

    with pytest.raises(ValueError):
        fitted.transform(pd.DataFrame({"Area": [1.0, np.nan]}))


# --- Test to_onehot ---


def test_to_onehot_basic_and_empty():
    X_disc = pd.DataFrame(
        {"Area": ["Area=q1", "Area=q2", "Area=q1"], "Extent": ["Extent=q2", "Extent=q1", "Extent=q2"]},
        index=[5, 7, 9],
    )
    onehot = to_onehot(X_disc)

    assert list(onehot.index) == [5, 7, 9]
    assert list(onehot.columns) == ["Area=q1", "Area=q2", "Extent=q1", "Extent=q2"]
    assert all(dtype == bool for dtype in onehot.dtypes)
    assert onehot.loc[5, "Area=q1"] and not onehot.loc[5, "Area=q2"]
    assert onehot.loc[7, "Extent=q1"] and not onehot.loc[7, "Extent=q2"]

    empty = to_onehot(pd.DataFrame(columns=["Area"], index=[]))
    assert empty.empty


def test_to_onehot_errors():
    with pytest.raises(TypeError):
        to_onehot([["a", "b"]])

    with pytest.raises(ValueError):
        to_onehot(pd.DataFrame({"Area": ["Area=q1", None]}))

    with pytest.raises(ValueError):
        to_onehot(pd.DataFrame({"A": ["x", "y"], "B": ["x", "z"]}))


# --- Test mine_class_rules ---


def test_mine_class_rules_exact_metrics():
    # Bộ nhỏ 10 dòng để đối chiếu phép tính tay:
    # A = {"Area=q1"} xuất hiện ở dòng 0,1,2,3 (n_ant=4)
    # C = "BOMBAY" xuất hiện ở dòng 0,1,4 (n_cls=3) -> n_both = 2
    X_disc = pd.DataFrame(
        {
            "Area": [
                "Area=q1", "Area=q1", "Area=q1", "Area=q1",
                "Area=q2", "Area=q2", "Area=q2", "Area=q2", "Area=q2", "Area=q2",
            ],
            "Shape": [
                "Shape=q1", "Shape=q1", "Shape=q2", "Shape=q2",
                "Shape=q1", "Shape=q2", "Shape=q2", "Shape=q2", "Shape=q2", "Shape=q2",
            ],
        },
        index=list(range(100, 110)),  # index không bắt đầu từ 0
    )
    y = pd.Series(
        ["BOMBAY", "BOMBAY", "DERMASON", "DERMASON",
         "BOMBAY", "DERMASON", "DERMASON", "DERMASON", "DERMASON", "DERMASON"],
        index=list(range(100, 110)),
        name="Class",
    )

    rules = mine_class_rules(X_disc, y, min_support_in_class=0.5, min_confidence=0.0, max_len=2)
    assert list(rules.columns) == RULE_COLUMNS

    row = rules[(rules["consequent"] == "BOMBAY") & (rules["antecedent"] == frozenset({"Area=q1"}))]
    assert len(row) == 1
    r = row.iloc[0]

    # Đối chiếu công thức tay (N=10, n_ant=4, n_cls=3, n_both=2)
    assert r["support"] == pytest.approx(2 / 10, abs=1e-12)
    assert r["support_in_class"] == pytest.approx(2 / 3, abs=1e-12)
    assert r["confidence"] == pytest.approx(2 / 4, abs=1e-12)
    assert r["lift"] == pytest.approx((2 / 4) / (3 / 10), abs=1e-12)
    assert r["kulczynski"] == pytest.approx(0.5 * (2 / 4 + 2 / 3), abs=1e-12)
    assert r["imbalance_ratio"] == pytest.approx(abs(4 - 3) / (4 + 3 - 2), abs=1e-12)


def test_mine_class_rules_finds_minority_class_and_respects_filters():
    # Lớp thiểu số 2/50 = 4% (< 5% toàn cục), nhưng support trong lớp = 100%
    areas = ["Area=q9"] * 2 + ["Area=q1"] * 48
    labels = ["RARE"] * 2 + ["MAJOR"] * 48
    X_disc = pd.DataFrame({"Area": areas})
    y = pd.Series(labels, name="Class")

    rules = mine_class_rules(X_disc, y, min_support_in_class=0.5, min_confidence=0.9, max_len=1)
    assert set(rules["consequent"]) == {"RARE", "MAJOR"}
    assert all(len(ant) <= 1 for ant in rules["antecedent"])
    assert all(rules["confidence"] >= 0.9)

    rare_row = rules[rules["consequent"] == "RARE"].iloc[0]
    assert rare_row["support"] == pytest.approx(2 / 50)
    assert rare_row["support_in_class"] == pytest.approx(1.0)
    assert rare_row["confidence"] == pytest.approx(1.0)
    assert rare_row["lift"] == pytest.approx(25.0)
    assert rare_row["kulczynski"] == pytest.approx(1.0)
    assert rare_row["imbalance_ratio"] == pytest.approx(0.0)


def test_mine_class_rules_empty_and_validation():
    X_disc = pd.DataFrame({"Area": ["Area=q1", "Area=q2", "Area=q1", "Area=q2"]})
    y = pd.Series(["A", "A", "B", "B"], name="Class")

    empty = mine_class_rules(X_disc, y, min_support_in_class=0.5, min_confidence=0.99, max_len=1)
    assert empty.empty
    assert list(empty.columns) == RULE_COLUMNS

    with pytest.raises(ValueError):
        mine_class_rules(X_disc, y.iloc[:2])

    with pytest.raises(ValueError):
        mine_class_rules(X_disc, y, min_support_in_class=0.0)

    with pytest.raises(ValueError):
        mine_class_rules(X_disc, y, min_confidence=1.5)

    with pytest.raises(ValueError):
        mine_class_rules(X_disc, y, max_len=0)

    with pytest.raises(ValueError):
        mine_class_rules(X_disc, pd.Series(["A", None, "B", "B"]))


# --- Test score_rules ---


def test_score_rules_recomputes_and_handles_unseen():
    rules = pd.DataFrame({
        "antecedent": [frozenset({"Area=q1"}), frozenset({"Area=q9"})],
        "consequent": ["A", "B"],
        "support": [0.99, 0.99],
        "support_in_class": [0.99, 0.99],
        "confidence": [0.99, 0.99],
        "lift": [2.0, 2.0],
        "kulczynski": [0.99, 0.99],
        "imbalance_ratio": [0.0, 0.0],
        "note": ["r1", "r2"],
    })
    X_new = pd.DataFrame({"Area": ["Area=q1", "Area=q1", "Area=q2", "Area=q2"]})
    y_new = pd.Series(["A", "B", "B", "B"])

    scored = score_rules(rules, X_new, y_new)

    # Không sửa DataFrame gốc
    assert rules.loc[0, "confidence"] == pytest.approx(0.99)
    assert "note" in scored.columns

    # Luật 1: n_ant=2, n_cls=1, n_both=1, N=4
    r0 = scored.iloc[0]
    assert r0["support"] == pytest.approx(1 / 4)
    assert r0["support_in_class"] == pytest.approx(1.0)
    assert r0["confidence"] == pytest.approx(0.5)
    assert r0["lift"] == pytest.approx(0.5 / 0.25)
    assert r0["kulczynski"] == pytest.approx(0.5 * (0.5 + 1.0))
    assert r0["imbalance_ratio"] == pytest.approx(abs(2 - 1) / (2 + 1 - 1))

    # Luật 2: item "Area=q9" chưa từng xuất hiện -> n_ant=0, n_both=0
    r1 = scored.iloc[1]
    assert r1["support"] == pytest.approx(0.0)
    assert r1["support_in_class"] == pytest.approx(0.0)
    assert np.isnan(r1["confidence"])
    assert np.isnan(r1["lift"])
    assert np.isnan(r1["kulczynski"])
    assert r1["imbalance_ratio"] == pytest.approx(1.0)


def test_score_rules_empty_and_validation():
    empty_rules = pd.DataFrame(columns=["antecedent", "consequent"])
    X_new = pd.DataFrame({"Area": ["Area=q1", "Area=q2"]})
    y_new = pd.Series(["A", "B"])

    out = score_rules(empty_rules, X_new, y_new)
    assert out.empty
    assert list(out.columns) == RULE_COLUMNS

    with pytest.raises(ValueError):
        score_rules(pd.DataFrame({"foo": [1]}), X_new, y_new)
