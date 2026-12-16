"""Đọc dữ liệu gốc UCI, loại dòng trùng, tách X và y.

Người sở hữu: Tiền (B1). Module khác chỉ import, không sửa.
Chữ ký hàm: docs/rules/INTERFACES_v1.md §4 "data".
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd


def load_raw(path: Path | None = None) -> pd.DataFrame:
    """Đọc dữ liệu gốc Dry Bean.

    Đầu vào: đường dẫn file (None = mặc định trong `config.DATA_RAW`).
    Đầu ra: DataFrame 13.611 × 17, giữ nguyên tên cột gốc.
    Người sở hữu: Tiền – B1.
    """
    raise NotImplementedError("Tiền – B1")


def drop_exact_duplicates(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Loại các dòng trùng hoàn toàn.

    Đầu vào: DataFrame gốc.
    Đầu ra: (DataFrame 13.543 dòng, index đặt lại 0…n−1;
    báo cáo {"n_removed", "by_class"}).
    Người sở hữu: Tiền – B1.
    """
    raise NotImplementedError("Tiền – B1")


def get_xy(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Tách đặc trưng và nhãn.

    Đầu vào: DataFrame có 16 cột đặc trưng và cột `Class`.
    Đầu ra: (X 16 cột tên gốc, y là Series tên `Class`).
    Người sở hữu: Tiền – B1.
    """
    raise NotImplementedError("Tiền – B1")
