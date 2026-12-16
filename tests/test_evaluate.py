"""Test khung module `evaluate` (Toàn – A1): chỉ kiểm import được và đủ tên theo INTERFACES_v1.md §4.

Người sở hữu (Toàn) bổ sung test cho logic khi điền thân hàm.
"""
import importlib

MODULE = "src.evaluate.evaluate"
FUNCTIONS = ['cv_splitter', 'compute_metrics', 'cv_evaluate', 'summarize_cv']


def test_import_module():
    importlib.import_module(MODULE)
    importlib.import_module("src.evaluate")


def test_functions_exist():
    mod = importlib.import_module(MODULE)
    for name in FUNCTIONS:
        assert callable(getattr(mod, name, None)), f"thiếu hàm {name}"


def test_package_reexports():
    pkg = importlib.import_module("src.evaluate")
    for name in ['cv_splitter', 'compute_metrics', 'cv_evaluate', 'summarize_cv']:
        assert hasattr(pkg, name), f"__init__.py chưa export {name}"
