"""Tiền xử lý dùng chung: pipeline chuẩn hóa và phát hiện ngoại lai IQR.

Người sở hữu: Tiền (B1). Module khác chỉ import, không sửa.
Chữ ký hàm: docs/rules/INTERFACES_v1.md §4 "preprocess".
"""
from __future__ import annotations

import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def make_pipeline(model, scale: bool = True) -> Pipeline:
    """Bọc mô hình trong Pipeline để chuẩn hóa bên trong từng fold.

    Đầu vào:
        model: Mô hình machine learning.
        scale: True để chuẩn hóa, False để bỏ qua chuẩn hóa.

    Đầu ra:
        Pipeline gồm bước scale và model.
    """
    scaler = StandardScaler() if scale else "passthrough"

    return Pipeline([
        ("scale", scaler),
        ("model", model),
    ])


def iqr_outlier_mask(
    X_fit: pd.DataFrame,
    X: pd.DataFrame | None = None,
    k: float = 1.5
) -> pd.Series:
    """Đánh dấu ngoại lai bằng IQR.

    Ngưỡng Q1, Q3 chỉ được tính từ X_fit (thường là train của fold).
    X là dữ liệu cần kiểm tra; nếu None thì kiểm tra chính X_fit.

    Trả về:
        Series bool, True nếu một dòng có ít nhất một đặc trưng
        nằm ngoài khoảng [Q1 - k*IQR, Q3 + k*IQR].
    """
    if not isinstance(X_fit, pd.DataFrame):
        raise TypeError("X_fit phải là pandas DataFrame.")

    if X_fit.empty:
        raise ValueError("X_fit không được rỗng.")

    if k <= 0:
        raise ValueError("k phải lớn hơn 0.")

    if not all(pd.api.types.is_numeric_dtype(dtype) for dtype in X_fit.dtypes):
        raise TypeError("Các cột trong X_fit phải là dữ liệu số.")

    if X is None:
        X = X_fit

    if not isinstance(X, pd.DataFrame):
        raise TypeError("X phải là pandas DataFrame.")

    if list(X.columns) != list(X_fit.columns):
        raise ValueError("X phải có cùng các cột và thứ tự với X_fit.")

    if not all(pd.api.types.is_numeric_dtype(dtype) for dtype in X.dtypes):
        raise TypeError("Các cột trong X phải là dữ liệu số.")

    if X_fit.isna().any().any() or X.isna().any().any():
        raise ValueError("X_fit và X không được chứa giá trị thiếu.")

    # Chỉ học Q1, Q3 từ tập fit.
    q1 = X_fit.quantile(0.25)
    q3 = X_fit.quantile(0.75)

    iqr = q3 - q1

    lower_bound = q1 - k * iqr
    upper_bound = q3 + k * iqr

    # Một dòng là ngoại lai nếu có ít nhất một đặc trưng vượt ngưỡng.
    outlier_mask = (
        (X.lt(lower_bound, axis="columns"))
        | (X.gt(upper_bound, axis="columns"))
    ).any(axis=1)

    return outlier_mask.astype(bool)
