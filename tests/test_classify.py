"""Test khung module `classify` (Toàn – A2): chỉ kiểm import được và đủ tên theo INTERFACES_v1.md §4.

Người sở hữu (Toàn) bổ sung test cho logic khi điền thân hàm.
"""
import importlib

MODULE = "src.classify.classify"
FUNCTIONS = ['make_baselines', 'make_models', 'param_grids', 'make_svm_paper']


def test_import_module():
    importlib.import_module(MODULE)
    importlib.import_module("src.classify")


def test_functions_exist():
    mod = importlib.import_module(MODULE)
    for name in FUNCTIONS:
        assert callable(getattr(mod, name, None)), f"thiếu hàm {name}"


def test_package_reexports():
    pkg = importlib.import_module("src.classify")
    for name in ['make_baselines', 'make_models', 'param_grids', 'make_svm_paper']:
        assert hasattr(pkg, name), f"__init__.py chưa export {name}"
