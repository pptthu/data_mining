"""Đọc dữ liệu gốc UCI, loại dòng trùng, tách X và y.

Người sở hữu: Tiền (B1). Module khác chỉ import, không sửa.
Chữ ký hàm: docs/rules/INTERFACES_v1.md §4 "data".
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.config import DATA_RAW, FEATURES, TARGET


def load_raw(path: Path | None = None) -> pd.DataFrame:
    """Đọc dữ liệu gốc Dry Bean từ đúng sheet dữ liệu.

    Đầu vào: đường dẫn file (None = mặc định trong config.DATA_RAW).
    Đầu ra: DataFrame giữ nguyên tên cột gốc.
    """
    if path is None:
        path = DATA_RAW / "Dry_Bean_Dataset.xlsx"

    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"Không tìm thấy file dữ liệu: {path}")

    if path.suffix.lower() not in {".xlsx", ".xls"}:
        raise ValueError(f"Định dạng file không được hỗ trợ: {path.suffix}")

    df = pd.read_excel(
        path,
        sheet_name="Dry_Beans_Dataset",
        engine="openpyxl",
    )

    expected_columns = FEATURES + [TARGET]
    missing = [col for col in expected_columns if col not in df.columns]

    if missing:
        raise ValueError(
            f"File dữ liệu thiếu các cột: {missing}. "
            f"Các cột hiện có: {df.columns.tolist()}"
        )

    # Giữ đúng thứ tự 16 đặc trưng và nhãn theo config.
    df = df[expected_columns].copy()

    if df.empty:
        raise ValueError("Dữ liệu đọc được đang rỗng.")

    if df.isna().any().any():
        raise ValueError("Dữ liệu có giá trị thiếu, cần kiểm tra trước khi xử lý.")

    return df


def drop_exact_duplicates(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Loại các dòng trùng hoàn toàn.

    Đầu vào: DataFrame gốc.
    Đầu ra: (DataFrame đã loại trùng, index từ 0;
    báo cáo {"n_removed", "by_class"}).
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("df phải là pandas DataFrame.")

    if TARGET not in df.columns:
        raise ValueError(f"Không tìm thấy cột nhãn {TARGET!r}.")

    if df.empty:
        raise ValueError("Không thể loại trùng trên DataFrame rỗng.")

    duplicate_mask = df.duplicated(keep="first")

    # Đếm số dòng trùng bị loại theo từng lớp.
    by_class = (
        df.loc[duplicate_mask, TARGET]
        .value_counts()
        .sort_index()
        .to_dict()
    )

    cleaned = (
        df.drop_duplicates(keep="first")
        .reset_index(drop=True)
    )

    report = {
        "n_removed": int(duplicate_mask.sum()),
        "by_class": {
            str(label): int(count)
            for label, count in by_class.items()
        },
    }

    return cleaned, report


def get_xy(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Tách đặc trưng và nhãn.

    Đầu vào: DataFrame có 16 cột đặc trưng và cột Class.
    Đầu ra: (X 16 cột tên gốc, y là Series tên Class).
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("df phải là pandas DataFrame.")

    expected_columns = FEATURES + [TARGET]
    missing = [col for col in expected_columns if col not in df.columns]

    if missing:
        raise ValueError(f"DataFrame thiếu các cột: {missing}")

    X = df[FEATURES].copy()
    y = df[TARGET].copy()

    return X, y
