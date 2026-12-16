"""Module `evaluate` – người sở hữu: Toàn (A1). Xem docs/rules/INTERFACES_v1.md.

File __init__.py chỉ Thư sửa (qua PR).
"""
from .evaluate import cv_splitter, compute_metrics, cv_evaluate, summarize_cv

__all__ = ['cv_splitter', 'compute_metrics', 'cv_evaluate', 'summarize_cv']
