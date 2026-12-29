"""Unit tests cho module data (B1 - Tiền)."""

import pandas as pd
import pytest

from src.data.data import load_raw, drop_exact_duplicates, get_xy
from src.config import FEATURES, TARGET


def sample_dataframe():
    """Tạo dữ liệu mẫu có một dòng trùng."""
    data = {
        feature: [1.0, 2.0, 1.0]
        for feature in FEATURES
    }
    data[TARGET] = ["HOROZ", "CALI", "HOROZ"]
    return pd.DataFrame(data)


def test_load_raw():
    """Kiểm tra đọc đúng sheet dữ liệu Excel."""
    df = load_raw()

    assert df.shape == (13611, 17)
    assert df.columns.tolist() == FEATURES + [TARGET]
    assert not df.isna().any().any()


def test_drop_exact_duplicates():
    """Kiểm tra loại dòng trùng hoàn toàn."""
    df = sample_dataframe()

    cleaned, report = drop_exact_duplicates(df)

    assert len(cleaned) == 2
    assert cleaned.index.tolist() == [0, 1]
    assert report["n_removed"] == 1
    assert report["by_class"] == {"HOROZ": 1}


def test_drop_exact_duplicates_no_duplicate():
    """Kiểm tra dữ liệu không có dòng trùng."""
    df = sample_dataframe().iloc[:2].copy()

    cleaned, report = drop_exact_duplicates(df)

    assert len(cleaned) == 2
    assert report["n_removed"] == 0
    assert report["by_class"] == {}


def test_get_xy():
    """Kiểm tra tách đặc trưng và nhãn."""
    df = sample_dataframe()

    X, y = get_xy(df)

    assert X.columns.tolist() == FEATURES
    assert y.name == TARGET
    assert X.shape == (3, 16)
    assert y.shape == (3,)


def test_get_xy_missing_column():
    """Kiểm tra báo lỗi khi thiếu cột."""
    df = sample_dataframe().drop(columns=[FEATURES[0]])

    with pytest.raises(ValueError):
        get_xy(df)
