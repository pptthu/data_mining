"""Phân cụm: K-means, Hierarchical, DBSCAN và các chỉ số đánh giá cụm.

Người sở hữu: Toàn (A4). Module khác chỉ import, không sửa.
Chữ ký hàm: docs/rules/INTERFACES_v1.md §4 "cluster".
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from src.config import SEED


def stratified_sample(X, y, n: int = 3000, seed: int = SEED) -> pd.Index:
    """Lấy mẫu phân tầng theo giống (dùng cho Hierarchical).

    Đầu vào: X, y, cỡ mẫu, seed. Đầu ra: Index các dòng được chọn.
    Người sở hữu: Toàn – A4.
    """
    raise NotImplementedError("Toàn – A4")


def run_kmeans(X, k, seed=SEED) -> np.ndarray:
    """Chạy K-means. Đầu vào: X, số cụm k, seed. Đầu ra: mảng nhãn cụm.

    Người sở hữu: Toàn – A4.
    """
    raise NotImplementedError("Toàn – A4")


def run_hierarchical(X, k, linkage="ward") -> np.ndarray:
    """Chạy Hierarchical (agglomerative). Đầu vào: X, số cụm k, kiểu linkage.

    Đầu ra: mảng nhãn cụm. Người sở hữu: Toàn – A4.
    """
    raise NotImplementedError("Toàn – A4")


def run_dbscan(X, eps, min_samples) -> np.ndarray:
    """Chạy DBSCAN. Đầu vào: X, eps, min_samples.

    Đầu ra: mảng nhãn cụm, nhãn -1 = nhiễu. Người sở hữu: Toàn – A4.
    """
    raise NotImplementedError("Toàn – A4")


def k_distance(X, k: int) -> np.ndarray:
    """Khoảng cách tới láng giềng thứ k, đã sắp xếp (để chọn eps).

    Đầu vào: X, k. Đầu ra: mảng khoảng cách. Người sở hữu: Toàn – A4.
    """
    raise NotImplementedError("Toàn – A4")


def internal_scores(X, labels) -> dict:
    """Chỉ số nội: {"sse", "silhouette"}.

    Đầu vào: X, nhãn cụm. Người sở hữu: Toàn – A4.
    """
    raise NotImplementedError("Toàn – A4")


def external_scores(labels, y) -> dict:
    """Chỉ số ngoại so với nhãn thật: {"entropy", "purity"}.

    Đầu vào: nhãn cụm, nhãn giống. Người sở hữu: Toàn – A4.
    """
    raise NotImplementedError("Toàn – A4")
