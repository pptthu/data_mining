"""Bộ phân lớp dựa trên luật theo khung CBA, theo API scikit-learn.

Người sở hữu: Tiền (B3). Module khác chỉ import, không sửa.
Chữ ký hàm: docs/rules/INTERFACES_v1.md §4 "cba".
"""
from __future__ import annotations

import numpy as np
from sklearn.base import BaseEstimator, ClassifierMixin


class CBAClassifier(BaseEstimator, ClassifierMixin):
    """Phân lớp bằng luật kết hợp (CBA).

    Tham số: n_bins, min_support_in_class, min_confidence, max_len,
    predict_mode ∈ {"first", "vote"}.
    Thuộc tính sau fit: `rules_` (DataFrame), `default_class_`, `n_rules_`, `avg_rule_len_`.
    Người sở hữu: Tiền – B3.
    """

    def __init__(self, n_bins=5, min_support_in_class=0.05, min_confidence=0.5, max_len=3, predict_mode="first"):
        self.n_bins = n_bins
        self.min_support_in_class = min_support_in_class
        self.min_confidence = min_confidence
        self.max_len = max_len
        self.predict_mode = predict_mode

    def fit(self, X, y):
        """Rời rạc hóa, khai phá, xếp hạng (confidence → support → luật ngắn),
        tỉa database coverage, loại lift < 1, chọn giống mặc định;
        tất cả chỉ trên dữ liệu được truyền vào. Đầu ra: self.
        """
        raise NotImplementedError("Tiền – B3")

    def predict(self, X) -> np.ndarray:
        """Dự đoán giống cho từng dòng theo `predict_mode`. Đầu ra: mảng nhãn."""
        raise NotImplementedError("Tiền – B3")
