"""Tiền xử lý dùng chung: pipeline chuẩn hóa và phát hiện ngoại lai IQR.

Người sở hữu: Tiền (B1). Module khác chỉ import, không sửa.
Chữ ký hàm: docs/rules/INTERFACES_v1.md §4 "preprocess".
"""
from __future__ import annotations

import pandas as pd
import sklearn.pipeline


def make_pipeline(model, scale: bool = True) -> sklearn.pipeline.Pipeline:
    """Bọc mô hình trong Pipeline để bước chuẩn hóa học trong từng fold.

    Đầu vào: estimator, cờ có chuẩn hóa hay không.
    Đầu ra: Pipeline [("scale", StandardScaler()), ("model", model)].
    Người sở hữu: Tiền – B1.
    """
    raise NotImplementedError("Tiền – B1")


def iqr_outlier_mask(X_fit: pd.DataFrame, X: pd.DataFrame | None = None, k: float = 1.5) -> pd.Series:
    """Đánh dấu ngoại lai theo IQR; ngưỡng chỉ học trên `X_fit`.

    Đầu vào: X_fit (train của fold), X cần đánh dấu (None = chính X_fit), hệ số k.
    Đầu ra: Series bool, True = ngoại lai.
    Người sở hữu: Tiền – B1.
    """
    raise NotImplementedError("Tiền – B1")
