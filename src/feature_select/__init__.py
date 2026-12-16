"""Module `feature_select` – người sở hữu: Toàn (A3). Xem docs/rules/INTERFACES_v1.md.

File __init__.py chỉ Thư sửa (qua PR).
"""
from .feature_select import correlation_filter, rank_info_gain, TopKSelector

__all__ = ['correlation_filter', 'rank_info_gain', 'TopKSelector']
