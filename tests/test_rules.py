"""Test khung module `rules` (Tiền – B2): chỉ kiểm import được và đủ tên theo INTERFACES_v1.md §4.

Người sở hữu (Tiền) bổ sung test cho logic khi điền thân hàm.
"""
import importlib

from sklearn.base import BaseEstimator, ClassifierMixin, TransformerMixin

MODULE = "src.rules.rules"
FUNCTIONS = ['to_onehot', 'mine_class_rules', 'score_rules']


def test_import_module():
    importlib.import_module(MODULE)
    importlib.import_module("src.rules")


def test_functions_exist():
    mod = importlib.import_module(MODULE)
    for name in FUNCTIONS:
        assert callable(getattr(mod, name, None)), f"thiếu hàm {name}"


def test_package_reexports():
    pkg = importlib.import_module("src.rules")
    for name in ['to_onehot', 'mine_class_rules', 'score_rules', 'QuantileDiscretizer']:
        assert hasattr(pkg, name), f"__init__.py chưa export {name}"


def test_class_QuantileDiscretizer():
    mod = importlib.import_module(MODULE)
    cls = getattr(mod, "QuantileDiscretizer", None)
    assert cls is not None, "thiếu lớp QuantileDiscretizer"
    assert issubclass(cls, BaseEstimator) and issubclass(cls, TransformerMixin)
    for meth in ['fit', 'transform']:
        assert callable(getattr(cls, meth, None)), f"thiếu phương thức {meth}"
