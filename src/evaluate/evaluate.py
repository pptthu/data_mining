"""Đánh giá dùng chung: stratified K-fold CV, Macro-F1, Accuracy, confusion matrix.

Người sở hữu: Toàn (A1). Module khác chỉ import, không sửa.
Chữ ký hàm: docs/rules/INTERFACES_v1.md §4 "evaluate".
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd
from sklearn.model_selection import StratifiedKFold

from src.config import N_FOLDS, SEED


def cv_splitter(n_splits: int = N_FOLDS, seed: int = SEED) -> StratifiedKFold:
    """Tạo bộ chia stratified K-fold dùng chung cho cả nhóm.

    Đầu vào: số fold, seed. Đầu ra: StratifiedKFold (có xáo trộn, seed cố định).
    Người sở hữu: Toàn – A1.
    """
    raise NotImplementedError("Toàn – A1")


def compute_metrics(y_true, y_pred) -> dict:
    """Tính các chỉ số phân lớp.

    Đầu vào: nhãn thật, nhãn dự đoán.
    Đầu ra: {"macro_f1", "accuracy", "per_class": DataFrame, "confusion": DataFrame}.
    Người sở hữu: Toàn – A1.
    """
    raise NotImplementedError("Toàn – A1")


def cv_evaluate(estimator, X, y, run_dir: Path | None = None, fit_params_fn=None) -> pd.DataFrame:
    """Chạy CV cho một estimator theo API scikit-learn.

    Đầu vào: estimator (fit/predict), X, y, thư mục log (tùy chọn),
    `fit_params_fn(y_train) -> dict` để truyền trọng số mẫu (XGBoost).
    Đầu ra: DataFrame mỗi fold một dòng: fold, n_train, n_val, macro_f1, accuracy, time_s.
    Người sở hữu: Toàn – A1.
    """
    raise NotImplementedError("Toàn – A1")


def summarize_cv(folds: pd.DataFrame) -> dict:
    """Tóm tắt kết quả CV.

    Đầu vào: DataFrame từ `cv_evaluate`. Đầu ra: mean ± std của từng chỉ số.
    Người sở hữu: Toàn – A1.
    """
    raise NotImplementedError("Toàn – A1")
