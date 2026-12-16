"""Test khung module `cluster` (Toàn – A4): chỉ kiểm import được và đủ tên theo INTERFACES_v1.md §4.

Người sở hữu (Toàn) bổ sung test cho logic khi điền thân hàm.
"""
import importlib

MODULE = "src.cluster.cluster"
FUNCTIONS = ['stratified_sample', 'run_kmeans', 'run_hierarchical', 'run_dbscan', 'k_distance', 'internal_scores', 'external_scores']


def test_import_module():
    importlib.import_module(MODULE)
    importlib.import_module("src.cluster")


def test_functions_exist():
    mod = importlib.import_module(MODULE)
    for name in FUNCTIONS:
        assert callable(getattr(mod, name, None)), f"thiếu hàm {name}"


def test_package_reexports():
    pkg = importlib.import_module("src.cluster")
    for name in ['stratified_sample', 'run_kmeans', 'run_hierarchical', 'run_dbscan', 'k_distance', 'internal_scores', 'external_scores']:
        assert hasattr(pkg, name), f"__init__.py chưa export {name}"
