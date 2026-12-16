"""Module `preprocess` – người sở hữu: Tiền (B1). Xem docs/rules/INTERFACES_v1.md.

File __init__.py chỉ Thư sửa (qua PR).
"""
from .preprocess import make_pipeline, iqr_outlier_mask

__all__ = ['make_pipeline', 'iqr_outlier_mask']
