"""Test khung module `split` (Tiền – B1): chỉ kiểm import được và đủ tên theo INTERFACES_v1.md §4.

Người sở hữu (Tiền) bổ sung test cho logic khi điền thân hàm.
"""

import json

import pandas as pd
import pytest

from src.split import split as split_module
from src.split.split import (
    make_split,
    save_split,
    read_split,
    load_train,
    load_test,
)


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "Area": range(100, 200),
        "Perimeter": range(200, 300),
        "MajorAxisLength": range(300, 400),
        "MinorAxisLength": range(400, 500),
        "AspectRation": range(500, 600),
        "Eccentricity": range(600, 700),
        "ConvexArea": range(700, 800),
        "EquivDiameter": range(800, 900),
        "Extent": range(900, 1000),
        "Solidity": range(1000, 1100),
        "roundness": range(1100, 1200),
        "Compactness": range(1200, 1300),
        "ShapeFactor1": range(1300, 1400),
        "ShapeFactor2": range(1400, 1500),
        "ShapeFactor3": range(1500, 1600),
        "ShapeFactor4": range(1600, 1700),
        "Class": ["DERMASON", "SEKER"] * 50,
    })


def test_make_split(sample_df):
    split = make_split(sample_df, test_size=0.2, seed=42)

    assert split["n_rows"] == len(sample_df)
    assert split["seed"] == 42
    assert len(split["train_idx"]) + len(split["test_idx"]) == len(sample_df)
    assert set(split["train_idx"]).isdisjoint(set(split["test_idx"]))


def test_split_reproducible(sample_df):
    split1 = make_split(sample_df, test_size=0.2, seed=42)
    split2 = make_split(sample_df, test_size=0.2, seed=42)

    assert split1["train_idx"] == split2["train_idx"]
    assert split1["test_idx"] == split2["test_idx"]


def test_save_and_read_split(sample_df, tmp_path):
    split = make_split(sample_df)
    path = tmp_path / "split.json"

    save_split(split, path)
    loaded = read_split(path)

    assert loaded["content_hash"] == split["content_hash"]
    assert loaded["train_idx"] == split["train_idx"]
    assert loaded["test_idx"] == split["test_idx"]


def test_read_split_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_split(tmp_path / "missing.json")


def test_load_train_and_test(sample_df, monkeypatch):
    split = make_split(sample_df, test_size=0.2, seed=42)

    monkeypatch.setattr(
        split_module,
        "read_split",
        lambda path=None: split,
    )

    X_train, y_train = load_train(sample_df)

    assert len(X_train) == len(y_train)
    assert len(X_train) == len(split["train_idx"])

    X_test, y_test = load_test(sample_df, allow=True)

    assert len(X_test) == len(y_test)
    assert len(X_test) == len(split["test_idx"])


def test_load_test_requires_permission(sample_df):
    with pytest.raises(PermissionError):
        load_test(sample_df)


def test_detect_changed_data(sample_df, monkeypatch):
    split = make_split(sample_df)

    monkeypatch.setattr(
        split_module,
        "read_split",
        lambda path=None: split,
    )

    changed_df = sample_df.copy()
    changed_df.loc[0, "Area"] = 999999

    with pytest.raises(ValueError):
        load_train(changed_df)


def test_split_indices_cover_all_rows(sample_df):
    split = make_split(sample_df)

    all_indices = set(split["train_idx"]) | set(split["test_idx"])

    assert all_indices == set(range(len(sample_df)))
