"""Test src/config.py (Thư – L0b): chỉ kiểm import được và đủ tên theo INTERFACES_v1.md §4."""
import importlib

NAMES = ["SEED", "N_FOLDS", "TEST_SIZE", "TARGET", "FEATURES", "ROOT", "DATA_RAW", "SPLIT_FILE", "OUTPUTS", "SMOKE"]


def test_import_and_names():
    cfg = importlib.import_module("src.config")
    for name in NAMES:
        assert hasattr(cfg, name), f"thiếu {name}"
