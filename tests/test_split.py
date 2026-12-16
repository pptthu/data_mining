"""Test khung module `split` (Tiền – B1): chỉ kiểm import được và đủ tên theo INTERFACES_v1.md §4.

Người sở hữu (Tiền) bổ sung test cho logic khi điền thân hàm.
"""
import importlib

MODULE = "src.split.split"
FUNCTIONS = ['make_split', 'save_split', 'read_split', 'load_train', 'load_test']


def test_import_module():
    importlib.import_module(MODULE)
    importlib.import_module("src.split")


def test_functions_exist():
    mod = importlib.import_module(MODULE)
    for name in FUNCTIONS:
        assert callable(getattr(mod, name, None)), f"thiếu hàm {name}"


def test_package_reexports():
    pkg = importlib.import_module("src.split")
    for name in ['make_split', 'save_split', 'read_split', 'load_train', 'load_test']:
        assert hasattr(pkg, name), f"__init__.py chưa export {name}"
