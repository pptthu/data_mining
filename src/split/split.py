"""Chia train/test phân tầng, lưu và đọc file chia dùng chung; khóa tập test.

Người sở hữu: Tiền (B1). Module khác chỉ import, không sửa.
Chữ ký hàm: docs/rules/INTERFACES_v1.md §4 "split".
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

from src.config import SEED, SPLIT_FILE, TEST_SIZE, TARGET
from src.data.data import get_xy


def _content_hash(df: pd.DataFrame) -> str:
    """Tạo SHA-256 từ nội dung và index của DataFrame."""
    hashed = pd.util.hash_pandas_object(df, index=True).values
    return hashlib.sha256(hashed.tobytes()).hexdigest()


def _validate_split(df: pd.DataFrame, split: dict) -> None:
    """Kiểm tra split có khớp với dữ liệu hiện tại không."""
    if len(df) != split["n_rows"]:
        raise ValueError("Số dòng dữ liệu không khớp file split.")

    if _content_hash(df) != split["content_hash"]:
        raise ValueError("Dữ liệu đã thay đổi, không thể dùng file split cũ.")

    train_idx = split["train_idx"]
    test_idx = split["test_idx"]

    if len(set(train_idx)) != len(train_idx):
        raise ValueError("train_idx có chỉ số trùng.")

    if len(set(test_idx)) != len(test_idx):
        raise ValueError("test_idx có chỉ số trùng.")

    if set(train_idx) & set(test_idx):
        raise ValueError("Train và test bị trùng chỉ số.")

    all_idx = set(train_idx) | set(test_idx)
    if all_idx != set(range(len(df))):
        raise ValueError("Train và test không bao phủ đúng toàn bộ dữ liệu.")


def make_split(
    df: pd.DataFrame,
    test_size: float = TEST_SIZE,
    seed: int = SEED
) -> dict:
    """Chia phân tầng theo Class.

    Đầu vào: DataFrame đã loại trùng, tỉ lệ test, seed.
    Đầu ra: dict chứa thông tin train/test và content_hash.
    """
    if TARGET not in df.columns:
        raise ValueError(f"Thiếu cột mục tiêu: {TARGET}")

    if not 0 < test_size < 1:
        raise ValueError("test_size phải nằm trong khoảng (0, 1).")

    if df.empty:
        raise ValueError("Không thể chia DataFrame rỗng.")

    indices = list(range(len(df)))

    train_idx, test_idx = train_test_split(
        indices,
        test_size=test_size,
        random_state=seed,
        stratify=df[TARGET],
    )

    return {
        "seed": seed,
        "test_size": test_size,
        "n_rows": len(df),
        "train_idx": train_idx,
        "test_idx": test_idx,
        "content_hash": _content_hash(df),
    }


def save_split(split: dict, path: Path = SPLIT_FILE) -> None:
    """Ghi dict chia dữ liệu ra file JSON."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        json.dump(split, file, ensure_ascii=False, indent=2)


def read_split(path: Path = SPLIT_FILE) -> dict:
    """Đọc file chia dữ liệu."""
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"Không tìm thấy file split: {path}")

    with path.open("r", encoding="utf-8") as file:
        split = json.load(file)

    required = {
        "seed",
        "test_size",
        "n_rows",
        "train_idx",
        "test_idx",
        "content_hash",
    }

    if not isinstance(split, dict) or not required.issubset(split):
        raise ValueError("File split không đúng cấu trúc yêu cầu.")

    return split


def load_train(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Lấy phần train theo file chia dùng chung."""
    split = read_split()
    _validate_split(df, split)

    X, y = get_xy(df)
    train_idx = split["train_idx"]

    return X.iloc[train_idx].copy(), y.iloc[train_idx].copy()


def load_test(
    df: pd.DataFrame,
    allow: bool = False
) -> tuple[pd.DataFrame, pd.Series]:
    """Lấy phần test; chỉ gọi tại gate G3."""
    if allow is not True:
        raise PermissionError(
            "Tập test đang bị khóa. Chỉ mở tại gate G3 bằng allow=True."
        )

    split = read_split()
    _validate_split(df, split)

    X, y = get_xy(df)
    test_idx = split["test_idx"]

    return X.iloc[test_idx].copy(), y.iloc[test_idx].copy()
