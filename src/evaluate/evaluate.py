"""Đánh giá dùng chung: stratified K-fold CV, Macro-F1, Accuracy, confusion matrix.

Người sở hữu: Toàn (A1). Module khác chỉ import, không sửa.
Chữ ký hàm: docs/rules/INTERFACES_v1.md §4 "evaluate".
"""
from __future__ import annotations

import time
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_recall_fscore_support
from sklearn.model_selection import StratifiedKFold

from src.config import N_FOLDS, SEED

METRICS = ["macro_f1", "accuracy", "time_s"]


def cv_splitter(n_splits: int = N_FOLDS, seed: int = SEED) -> StratifiedKFold:
    """Tạo bộ chia stratified K-fold dùng chung cho cả nhóm.

    Đầu vào: số fold, seed. Đầu ra: StratifiedKFold (có xáo trộn, seed cố định).
    Người sở hữu: Toàn – A1.
    """
    return StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=seed)


def compute_metrics(y_true, y_pred) -> dict:
    """Tính các chỉ số phân lớp.

    Đầu vào: nhãn thật, nhãn dự đoán.
    Đầu ra: {"macro_f1", "accuracy", "per_class": DataFrame, "confusion": DataFrame}.
    `per_class` có cột precision, recall, f1, support, mỗi giống một dòng.
    `confusion`: hàng = nhãn thật, cột = nhãn dự đoán.
    Người sở hữu: Toàn – A1.
    """
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)
    # Nhãn lấy từ cả y_true và y_pred để lớp bị đoán nhầm vẫn có dòng/cột riêng
    labels = np.unique(np.concatenate([y_true, y_pred]))

    precision, recall, f1, support = precision_recall_fscore_support(
        y_true, y_pred, labels=labels, zero_division=0
    )
    per_class = pd.DataFrame(
        {"precision": precision, "recall": recall, "f1": f1, "support": support},
        index=pd.Index(labels, name="class"),
    )
    confusion = pd.DataFrame(
        confusion_matrix(y_true, y_pred, labels=labels),
        index=pd.Index(labels, name="true"),
        columns=pd.Index(labels, name="pred"),
    )
    return {
        "macro_f1": float(f1_score(y_true, y_pred, labels=labels, average="macro", zero_division=0)),
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "per_class": per_class,
        "confusion": confusion,
    }


def cv_evaluate(estimator, X, y, run_dir: Path | None = None, fit_params_fn=None) -> pd.DataFrame:
    """Chạy CV cho một estimator theo API scikit-learn.

    Đầu vào: estimator (fit/predict), X (DataFrame), y (Series), thư mục log (tùy chọn),
    `fit_params_fn(y_train) -> dict` để truyền trọng số mẫu (XGBoost).
    Đầu ra: DataFrame mỗi fold một dòng: fold, n_train, n_val, macro_f1, accuracy, time_s.
    Có `run_dir` thì ghi thêm `folds.csv` và `oof_pred.csv` (row, fold, y_true, y_pred).
    Mỗi fold fit một bản `clone(estimator)` mới, nên mọi bước học tham số nằm trong
    estimator (Pipeline, GridSearchCV) chỉ học trên train của fold đó.
    Người sở hữu: Toàn – A1.
    """
    rows, oof = [], []
    for k, (tr, va) in enumerate(cv_splitter().split(X, y)):
        X_tr, X_va = X.iloc[tr], X.iloc[va]
        y_tr, y_va = y.iloc[tr], y.iloc[va]
        fit_params = fit_params_fn(y_tr) if fit_params_fn is not None else {}

        start = time.perf_counter()
        model = clone(estimator).fit(X_tr, y_tr, **fit_params)
        y_hat = model.predict(X_va)
        elapsed = time.perf_counter() - start

        m = compute_metrics(y_va, y_hat)
        rows.append({
            "fold": k, "n_train": len(tr), "n_val": len(va),
            "macro_f1": m["macro_f1"], "accuracy": m["accuracy"], "time_s": elapsed,
        })
        oof.append(pd.DataFrame({"row": X_va.index, "fold": k, "y_true": y_va.to_numpy(), "y_pred": y_hat}))

    folds = pd.DataFrame(rows)
    if run_dir is not None:
        # run_log chỉ ghi run.log/config/env; nơi gọi mở và đóng run, hàm này chỉ ghi bảng
        run_dir = Path(run_dir)
        run_dir.mkdir(parents=True, exist_ok=True)
        folds.to_csv(run_dir / "folds.csv", index=False)
        pd.concat(oof, ignore_index=True).to_csv(run_dir / "oof_pred.csv", index=False)
    return folds


def summarize_cv(folds: pd.DataFrame) -> dict:
    """Tóm tắt kết quả CV.

    Đầu vào: DataFrame từ `cv_evaluate`.
    Đầu ra: {chỉ số: {"mean", "std"}} cho macro_f1, accuracy, time_s; std là độ lệch chuẩn mẫu (ddof=1).
    Người sở hữu: Toàn – A1.
    """
    return {c: {"mean": float(folds[c].mean()), "std": float(folds[c].std(ddof=1))} for c in METRICS}
