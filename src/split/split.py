"""Chia train/test phân tầng, lưu và đọc file chia dùng chung; khóa tập test.

Người sở hữu: Tiền (B1). Module khác chỉ import, không sửa.
Chữ ký hàm: docs/rules/INTERFACES_v1.md §4 "split".
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.config import SEED, SPLIT_FILE, TEST_SIZE


def make_split(df: pd.DataFrame, test_size: float = TEST_SIZE, seed: int = SEED) -> dict:
    """Chia phân tầng theo `Class`.

    Đầu vào: DataFrame đã loại trùng, tỉ lệ test, seed.
    Đầu ra: dict {"seed", "test_size", "n_rows", "train_idx", "test_idx", "content_hash"}.
    Người sở hữu: Tiền – B1.
    """
    raise NotImplementedError("Tiền – B1")


def save_split(split: dict, path: Path = SPLIT_FILE) -> None:
    """Ghi dict chia dữ liệu ra file JSON.

    Đầu vào: dict từ `make_split`, đường dẫn file. Đầu ra: không có.
    Người sở hữu: Tiền – B1.
    """
    raise NotImplementedError("Tiền – B1")


def read_split(path: Path = SPLIT_FILE) -> dict:
    """Đọc file chia dữ liệu.

    Đầu vào: đường dẫn file. Đầu ra: dict cùng dạng với `make_split`.
    Người sở hữu: Tiền – B1.
    """
    raise NotImplementedError("Tiền – B1")


def load_train(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Lấy phần train theo file chia dùng chung.

    Đầu vào: DataFrame đã loại trùng. Đầu ra: (X_train, y_train).
    Người sở hữu: Tiền – B1.
    """
    raise NotImplementedError("Tiền – B1")


def load_test(df: pd.DataFrame, allow: bool = False) -> tuple[pd.DataFrame, pd.Series]:
    """Lấy phần test; chỉ gọi tại gate G3.

    Đầu vào: DataFrame đã loại trùng, cờ `allow`.
    Đầu ra: (X_test, y_test). Ném `PermissionError` nếu `allow` khác True.
    Người sở hữu: Tiền – B1.
    """
    raise NotImplementedError("Tiền – B1")
