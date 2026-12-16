"""Tạo các mô hình phân lớp và lưới tham số.

Người sở hữu: Toàn (A2). Module khác chỉ import, không sửa.
Chữ ký hàm: docs/rules/INTERFACES_v1.md §4 "classify".
"""
from __future__ import annotations

# Bí danh kiểu để giữ nguyên chữ ký `dict[str, estimator]` trong INTERFACES_v1.md
from sklearn.base import BaseEstimator as estimator


def make_baselines() -> dict[str, estimator]:
    """Tạo các mô hình baseline.

    Đầu vào: không có.
    Đầu ra: dict tên → estimator: DummyClassifier, DecisionTreeClassifier() mặc định.
    Người sở hữu: Toàn – A2.
    """
    raise NotImplementedError("Toàn – A2")


def make_models(class_weight: bool) -> dict[str, estimator]:
    """Tạo 5 mô hình chính: DT, Naive Bayes, kNN, Random Forest, XGBoost.

    Đầu vào: có dùng trọng số lớp hay không.
    Đầu ra: dict tên → estimator (XGBoost bọc mã hóa nhãn bên trong).
    Người sở hữu: Toàn – A2.
    """
    raise NotImplementedError("Toàn – A2")


def param_grids() -> dict[str, dict]:
    """Lưới tham số nhỏ cho GridSearchCV.

    Đầu vào: không có. Đầu ra: dict tên mô hình → lưới tham số.
    Người sở hữu: Toàn – A2.
    """
    raise NotImplementedError("Toàn – A2")


def make_svm_paper() -> estimator:
    """SVM cho thí nghiệm đối chiếu bài gốc (B5 của Tiền chỉ gọi, không sửa).

    Đầu vào: không có. Đầu ra: estimator SVM.
    Người sở hữu: Toàn – A2.
    """
    raise NotImplementedError("Toàn – A2")
