"""Test khung module `cba` (Tiền – B3): chỉ kiểm import được và đủ tên theo INTERFACES_v1.md §4.

Người sở hữu (Tiền) bổ sung test cho logic khi điền thân hàm.
"""
import importlib

from sklearn.base import BaseEstimator, ClassifierMixin, TransformerMixin

MODULE = "src.cba.cba"
FUNCTIONS = []


def test_import_module():
    importlib.import_module(MODULE)
    importlib.import_module("src.cba")


def test_functions_exist():
    mod = importlib.import_module(MODULE)
    for name in FUNCTIONS:
        assert callable(getattr(mod, name, None)), f"thiếu hàm {name}"


def test_package_reexports():
    pkg = importlib.import_module("src.cba")
    for name in ['CBAClassifier']:
        assert hasattr(pkg, name), f"__init__.py chưa export {name}"


def test_class_CBAClassifier():
    mod = importlib.import_module(MODULE)
    cls = getattr(mod, "CBAClassifier", None)
    assert cls is not None, "thiếu lớp CBAClassifier"
    assert issubclass(cls, BaseEstimator) and issubclass(cls, ClassifierMixin)
    for meth in ['fit', 'predict']:
        assert callable(getattr(cls, meth, None)), f"thiếu phương thức {meth}"
