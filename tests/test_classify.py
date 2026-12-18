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


# ---------------------------------------------------------------- logic (A1: baseline)

from sklearn.dummy import DummyClassifier  # noqa: E402
from sklearn.tree import DecisionTreeClassifier  # noqa: E402

from src.classify.classify import make_baselines  # noqa: E402
from src.config import SEED  # noqa: E402


def test_make_baselines_models():
    models = make_baselines()
    assert set(models) == {"dummy", "dt_default"}
    # PURPOSE §7: "luôn đoán giống phổ biến nhất"
    assert isinstance(models["dummy"], DummyClassifier)
    assert models["dummy"].strategy == "most_frequent"
    # "Decision Tree với tham số mặc định": chỉ cố định random_state để chạy lại ra giống nhau
    dt = models["dt_default"]
    assert isinstance(dt, DecisionTreeClassifier)
    default = DecisionTreeClassifier().get_params()
    default["random_state"] = SEED
    assert dt.get_params() == default


def test_make_baselines_returns_new_objects():
    assert make_baselines()["dt_default"] is not make_baselines()["dt_default"]
