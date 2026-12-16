"""Module `split` – người sở hữu: Tiền (B1). Xem docs/rules/INTERFACES_v1.md.

File __init__.py chỉ Thư sửa (qua PR).
"""
from .split import make_split, save_split, read_split, load_train, load_test

__all__ = ['make_split', 'save_split', 'read_split', 'load_train', 'load_test']
