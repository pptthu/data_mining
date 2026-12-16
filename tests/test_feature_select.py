"""Test khung module `feature_select` (Toàn – A3): chỉ kiểm import được và đủ tên theo INTERFACES_v1.md §4.

Người sở hữu (Toàn) bổ sung test cho logic khi điền thân hàm.
"""
import importlib

from sklearn.base import BaseEstimator, ClassifierMixin, TransformerMixin

MODULE = "src.feature_select.feature_select"
FUNCTIONS = ['correlation_filter', 'rank_info_gain']


def test_import_module():
    importlib.import_module(MODULE)
    importlib.import_module("src.feature_select")


def test_functions_exist():
    mod = importlib.import_module(MODULE)
    for name in FUNCTIONS:
        assert callable(getattr(mod, name, None)), f"thiếu hàm {name}"


def test_package_reexports():
    pkg = importlib.import_module("src.feature_select")
    for name in ['correlation_filter', 'rank_info_gain', 'TopKSelector']:
        assert hasattr(pkg, name), f"__init__.py chưa export {name}"


def test_class_TopKSelector():
    mod = importlib.import_module(MODULE)
    cls = getattr(mod, "TopKSelector", None)
    assert cls is not None, "thiếu lớp TopKSelector"
    assert issubclass(cls, BaseEstimator) and issubclass(cls, TransformerMixin)
    for meth in ['fit', 'transform']:
        assert callable(getattr(cls, meth, None)), f"thiếu phương thức {meth}"
