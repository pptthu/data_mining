"""Chọn đặc trưng: lọc tương quan, xếp hạng Information Gain, bộ chọn top-k trong từng fold.

Người sở hữu: Toàn (A3). Module khác chỉ import, không sửa.
Chữ ký hàm: docs/rules/INTERFACES_v1.md §4 "feature_select".
"""
from __future__ import annotations

import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin

from src.config import SEED


def correlation_filter(X_fit: pd.DataFrame, threshold: float = 0.95) -> list[str]:
    """Bỏ đặc trưng tương quan cao, học trên `X_fit`.

    Đầu vào: X_fit (train của fold), ngưỡng tương quan.
    Đầu ra: danh sách tên cột giữ lại.
    Người sở hữu: Toàn – A3.
    """
    raise NotImplementedError("Toàn – A3")


def rank_info_gain(X_fit: pd.DataFrame, y_fit: pd.Series, seed: int = SEED) -> pd.Series:
    """Xếp hạng đặc trưng theo Information Gain, học trên `X_fit`, `y_fit`.

    Đầu vào: X_fit, y_fit, seed.
    Đầu ra: Series tên cột → điểm, sắp giảm dần.
    Người sở hữu: Toàn – A3.
    """
    raise NotImplementedError("Toàn – A3")


class TopKSelector(BaseEstimator, TransformerMixin):
    """Chọn k đặc trưng tốt nhất; học trong `fit` trên train của fold.

    Tham số: k, corr_threshold. Thuộc tính sau fit: `selected_: list[str]`.
    Người sở hữu: Toàn – A3.
    """

    def __init__(self, k: int, corr_threshold: float = 0.95):
        self.k = k
        self.corr_threshold = corr_threshold

    def fit(self, X, y):
        """Học danh sách đặc trưng được chọn trên (X, y) của fold. Đầu ra: self."""
        raise NotImplementedError("Toàn – A3")

    def transform(self, X):
        """Giữ lại các cột trong `selected_`. Đầu ra: DataFrame k cột."""
        raise NotImplementedError("Toàn – A3")
