"""Luật kết hợp: rời rạc hóa theo phân vị, Apriori theo từng giống, chỉ số luật.

Người sở hữu: Tiền (B2). Module khác chỉ import, không sửa.
Chữ ký hàm: docs/rules/INTERFACES_v1.md §4 "rules".
"""
from __future__ import annotations

import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin


class QuantileDiscretizer(BaseEstimator, TransformerMixin):
    """Rời rạc hóa theo phân vị; ngưỡng học trong `fit` trên train.

    Tham số: n_bins. Đầu ra `transform`: DataFrame giá trị dạng "Area=q2".
    Người sở hữu: Tiền – B2.
    """

    def __init__(self, n_bins: int = 5):
        self.n_bins = n_bins

    def fit(self, X):
        """Học ngưỡng phân vị trên X (train). Đầu ra: self."""
        raise NotImplementedError("Tiền – B2")

    def transform(self, X) -> pd.DataFrame:
        """Gán mỗi giá trị vào bin đã học. Đầu ra: DataFrame dạng "Area=q2"."""
        raise NotImplementedError("Tiền – B2")


def to_onehot(X_disc: pd.DataFrame) -> pd.DataFrame:
    """Chuyển dữ liệu rời rạc thành bảng bool cho Apriori.

    Đầu vào: DataFrame rời rạc. Đầu ra: DataFrame bool (mỗi cột một item).
    Người sở hữu: Tiền – B2.
    """
    raise NotImplementedError("Tiền – B2")


def mine_class_rules(X_disc, y, min_support_in_class: float = 0.05, min_confidence: float = 0.0, max_len: int = 3) -> pd.DataFrame:
    """Khai phá luật {tổ hợp} → giống, Apriori riêng trên từng giống.

    Đầu vào: X rời rạc, y, ngưỡng support trong lớp, ngưỡng confidence, độ dài tối đa.
    Đầu ra: DataFrame cột antecedent (frozenset), consequent, support, support_in_class,
    confidence, lift, kulczynski, imbalance_ratio.
    Người sở hữu: Tiền – B2.
    """
    raise NotImplementedError("Tiền – B2")


def score_rules(rules: pd.DataFrame, X_disc, y) -> pd.DataFrame:
    """Tính lại support, confidence của bảng luật trên một tập khác (dùng ở B6).

    Đầu vào: bảng luật, X rời rạc, y. Đầu ra: bảng luật với chỉ số mới.
    Người sở hữu: Tiền – B2.
    """
    raise NotImplementedError("Tiền – B2")
