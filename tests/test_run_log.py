"""Test khung module `run_log` (Tiền – B1): chỉ kiểm import được và đủ tên theo INTERFACES_v1.md §4.

Người sở hữu (Tiền) bổ sung test cho logic khi điền thân hàm.
"""
import importlib

MODULE = "src.run_log.run_log"
FUNCTIONS = ['start_run', 'log', 'end_run']


def test_import_module():
    importlib.import_module(MODULE)
    importlib.import_module("src.run_log")


def test_functions_exist():
    mod = importlib.import_module(MODULE)
    for name in FUNCTIONS:
        assert callable(getattr(mod, name, None)), f"thiếu hàm {name}"


def test_package_reexports():
    pkg = importlib.import_module("src.run_log")
    for name in ['start_run', 'log', 'end_run']:
        assert hasattr(pkg, name), f"__init__.py chưa export {name}"
