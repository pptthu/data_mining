"""Luật kết hợp: rời rạc hóa theo phân vị, Apriori theo từng giống, chỉ số luật.

Người sở hữu: Tiền (B2). Module khác chỉ import, không sửa.
Chữ ký hàm: docs/rules/INTERFACES_v1.md §4 "rules".
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from mlxtend.frequent_patterns import apriori
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.utils.validation import check_is_fitted

RULE_COLUMNS: list[str] = [
    "antecedent",
    "consequent",
    "support",
    "support_in_class",
    "confidence",
    "lift",
    "kulczynski",
    "imbalance_ratio",
]


class QuantileDiscretizer(BaseEstimator, TransformerMixin):
    """Rời rạc hóa theo phân vị; ngưỡng học trong `fit` trên train.

    Tham số: n_bins (số bin mục tiêu, mặc định 5).
    Đầu ra `transform`: DataFrame giá trị dạng "Area=q2" (nhãn bắt đầu từ q1).
    Người sở hữu: Tiền – B2.
    """

    def __init__(self, n_bins: int = 5):
        self.n_bins = n_bins

    def fit(self, X):
        """Học ngưỡng phân vị trên X (train). Đầu ra: self."""
        if isinstance(self.n_bins, bool) or not isinstance(self.n_bins, int) or self.n_bins < 2:
            raise ValueError("n_bins phải là số nguyên >= 2.")
        if not isinstance(X, pd.DataFrame):
            raise TypeError("X phải là pandas DataFrame.")
        if X.empty:
            raise ValueError("Không thể học ngưỡng phân vị trên DataFrame rỗng.")
        if X.isna().any().any():
            raise ValueError("Dữ liệu X có giá trị thiếu (NaN).")

        probs = np.linspace(0.0, 1.0, self.n_bins + 1)
        columns = list(X.columns)
        bin_edges: dict[str, np.ndarray] = {}
        bin_labels: dict[str, list[str]] = {}
        n_bins_per_col: dict[str, int] = {}

        for col in columns:
            vals = pd.to_numeric(X[col], errors="raise").to_numpy(dtype=float)
            edges = np.unique(np.quantile(vals, probs))
            if len(edges) <= 2:
                # Cột hằng (1 giá trị duy nhất) hoặc chỉ có 2 biên -> 1 bin q1
                bin_edges[col] = np.array([edges[0], edges[-1]], dtype=float)
                bin_labels[col] = ["q1"]
                n_bins_per_col[col] = 1
            else:
                k = len(edges) - 1
                bin_edges[col] = edges.astype(float)
                bin_labels[col] = [f"q{i}" for i in range(1, k + 1)]
                n_bins_per_col[col] = k

        self.columns_ = columns
        self.bin_edges_ = bin_edges
        self.bin_labels_ = bin_labels
        self.n_bins_per_col_ = n_bins_per_col
        return self

    def transform(self, X) -> pd.DataFrame:
        """Gán mỗi giá trị vào bin đã học. Đầu ra: DataFrame dạng "Area=q2"."""
        check_is_fitted(self, ["columns_", "bin_edges_", "bin_labels_"])
        if not isinstance(X, pd.DataFrame):
            raise TypeError("X phải là pandas DataFrame.")

        missing = [col for col in self.columns_ if col not in X.columns]
        if missing:
            raise ValueError(f"DataFrame thiếu các cột đã học: {missing}")

        subset = X[self.columns_]
        if subset.isna().any().any():
            raise ValueError("Dữ liệu X có giá trị thiếu (NaN).")

        result: dict[str, list[str]] = {}
        for col in self.columns_:
            edges = self.bin_edges_[col]
            labels = self.bin_labels_[col]
            vals = pd.to_numeric(subset[col], errors="raise").to_numpy(dtype=float)
            if len(labels) == 1:
                result[col] = [f"{col}={labels[0]}"] * len(vals)
            else:
                # Khoảng bin kiểu (-inf, edges[1]], (edges[1], edges[2]], ..., (edges[-2], +inf)
                # Tự kẹp giá trị ngoài [min, max] train vào bin đầu/cuối.
                idx = np.searchsorted(edges[1:-1], vals, side="left")
                result[col] = [f"{col}={labels[i]}" for i in idx]

        return pd.DataFrame(result, index=X.index, columns=self.columns_)


def to_onehot(X_disc: pd.DataFrame) -> pd.DataFrame:
    """Chuyển dữ liệu rời rạc thành bảng bool cho Apriori.

    Đầu vào: DataFrame rời rạc. Đầu ra: DataFrame bool (mỗi cột một item).
    Người sở hữu: Tiền – B2.
    """
    if not isinstance(X_disc, pd.DataFrame):
        raise TypeError("X_disc phải là pandas DataFrame.")
    if X_disc.empty:
        return pd.DataFrame(index=X_disc.index, dtype=bool)
    if X_disc.isna().any().any():
        raise ValueError("X_disc có giá trị thiếu (NaN).")

    onehot = pd.get_dummies(X_disc, prefix="", prefix_sep="", dtype=bool)
    if not onehot.columns.is_unique:
        raise ValueError("Tên item bị trùng giữa nhiều cột; cần có tiền tố tên cột (ví dụ 'Area=q1').")
    return onehot.reindex(sorted(onehot.columns), axis=1)


def _compute_metrics(n_ant: int, n_cls: int, n_both: int, n_total: int) -> dict[str, float]:
    """Tính 6 chỉ số luật kết hợp A -> C từ các số đếm."""
    support = n_both / n_total if n_total > 0 else np.nan
    support_in_class = n_both / n_cls if n_cls > 0 else np.nan
    confidence = n_both / n_ant if n_ant > 0 else np.nan

    p_c = n_cls / n_total if n_total > 0 else np.nan
    if n_ant > 0 and n_cls > 0 and n_total > 0:
        lift = confidence / p_c
        kulczynski = 0.5 * (confidence + support_in_class)
    else:
        lift = np.nan
        kulczynski = np.nan

    denom = n_ant + n_cls - n_both
    imbalance_ratio = abs(n_ant - n_cls) / denom if denom > 0 else np.nan

    return {
        "support": float(support),
        "support_in_class": float(support_in_class),
        "confidence": float(confidence),
        "lift": float(lift),
        "kulczynski": float(kulczynski),
        "imbalance_ratio": float(imbalance_ratio),
    }


def mine_class_rules(
    X_disc,
    y,
    min_support_in_class: float = 0.05,
    min_confidence: float = 0.0,
    max_len: int = 3,
) -> pd.DataFrame:
    """Khai phá luật {tổ hợp} → giống, Apriori riêng trên từng giống.

    Đầu vào: X rời rạc, y, ngưỡng support trong lớp, ngưỡng confidence, độ dài tối đa.
    Đầu ra: DataFrame cột antecedent (frozenset), consequent, support, support_in_class,
    confidence, lift, kulczynski, imbalance_ratio.
    Người sở hữu: Tiền – B2.
    """
    if not isinstance(X_disc, pd.DataFrame):
        raise TypeError("X_disc phải là pandas DataFrame.")
    if X_disc.empty:
        raise ValueError("X_disc đang rỗng.")
    if len(X_disc) != len(y):
        raise ValueError("Số dòng của X_disc và y không khớp.")
    if not (0.0 < min_support_in_class <= 1.0):
        raise ValueError("min_support_in_class phải nằm trong (0, 1].")
    if not (0.0 <= min_confidence <= 1.0):
        raise ValueError("min_confidence phải nằm trong [0, 1].")
    if isinstance(max_len, bool) or not isinstance(max_len, int) or max_len < 1:
        raise ValueError("max_len phải là số nguyên >= 1.")

    y_arr = np.asarray(y)
    if pd.isna(y_arr).any():
        raise ValueError("y có giá trị thiếu (NaN).")

    onehot = to_onehot(X_disc)
    onehot_np = onehot.to_numpy(dtype=bool)
    col_to_idx = {col: i for i, col in enumerate(onehot.columns)}
    n_total = len(onehot_np)

    rows: list[dict] = []
    for cls in sorted(pd.unique(y_arr), key=str):
        cls_mask = y_arr == cls
        n_cls = int(cls_mask.sum())
        if n_cls == 0:
            continue

        sub_onehot = onehot.iloc[np.flatnonzero(cls_mask)]
        active_cols = sub_onehot.columns[sub_onehot.any(axis=0)]
        if len(active_cols) == 0:
            continue

        freq = apriori(
            sub_onehot[active_cols],
            min_support=min_support_in_class,
            use_colnames=True,
            max_len=max_len,
        )
        if freq.empty:
            continue

        for itemset in freq["itemsets"]:
            ant = frozenset(itemset)
            if not ant:
                continue
            idxs = [col_to_idx[item] for item in ant]
            ant_mask = onehot_np[:, idxs].all(axis=1)
            n_ant = int(ant_mask.sum())
            n_both = int((ant_mask & cls_mask).sum())

            metrics = _compute_metrics(n_ant, n_cls, n_both, n_total)
            if metrics["confidence"] < min_confidence:
                continue

            rows.append({
                "antecedent": ant,
                "consequent": cls,
                **metrics,
            })

    if not rows:
        return pd.DataFrame(columns=RULE_COLUMNS)

    rules_df = pd.DataFrame(rows, columns=RULE_COLUMNS)
    # Sắp xếp tất định: confidence giảm -> support giảm -> luật ngắn -> tên giống -> item
    rules_df["_len"] = rules_df["antecedent"].map(len)
    rules_df["_key"] = rules_df["antecedent"].map(lambda s: tuple(sorted(s)))
    rules_df["_cls"] = rules_df["consequent"].map(str)
    rules_df = (
        rules_df.sort_values(
            by=["confidence", "support", "_len", "_cls", "_key"],
            ascending=[False, False, True, True, True],
        )
        .drop(columns=["_len", "_key", "_cls"])
        .reset_index(drop=True)
    )
    return rules_df


def score_rules(rules: pd.DataFrame, X_disc, y) -> pd.DataFrame:
    """Tính lại support, confidence và các chỉ số của bảng luật trên tập khác (dùng ở B6).

    Đầu vào: bảng luật, X rời rạc, y. Đầu ra: bảng luật mới (không sửa bảng gốc) với chỉ số mới.
    Nếu tổ hợp tiền đề không xuất hiện (n(A) == 0), confidence/lift/kulczynski trả về NaN.
    Người sở hữu: Tiền – B2.
    """
    if not isinstance(rules, pd.DataFrame):
        raise TypeError("rules phải là pandas DataFrame.")
    required = {"antecedent", "consequent"}
    missing = required - set(rules.columns)
    if missing:
        raise ValueError(f"Bảng luật thiếu cột bắt buộc: {sorted(missing)}")
    if not isinstance(X_disc, pd.DataFrame):
        raise TypeError("X_disc phải là pandas DataFrame.")
    if X_disc.empty:
        raise ValueError("X_disc đang rỗng.")
    if len(X_disc) != len(y):
        raise ValueError("Số dòng của X_disc và y không khớp.")

    y_arr = np.asarray(y)
    if pd.isna(y_arr).any():
        raise ValueError("y có giá trị thiếu (NaN).")

    if rules.empty:
        out = rules.copy()
        for col in RULE_COLUMNS:
            if col not in out.columns:
                out[col] = pd.Series(dtype=float if col not in {"antecedent", "consequent"} else object)
        return out[RULE_COLUMNS + [c for c in out.columns if c not in RULE_COLUMNS]]

    onehot = to_onehot(X_disc)
    onehot_np = onehot.to_numpy(dtype=bool)
    col_to_idx = {col: i for i, col in enumerate(onehot.columns)}
    n_total = len(onehot_np)

    # Cache mặt nạ lớp để tránh so sánh lặp lại trên bảng luật lớn
    cls_masks: dict = {}
    cls_counts: dict = {}

    metric_rows: list[dict[str, float]] = []
    for _, row in rules.iterrows():
        ant = frozenset(row["antecedent"])
        cls = row["consequent"]
        if cls not in cls_masks:
            mask = y_arr == cls
            cls_masks[cls] = mask
            cls_counts[cls] = int(mask.sum())
        cls_mask = cls_masks[cls]
        n_cls = cls_counts[cls]

        if not ant or any(item not in col_to_idx for item in ant):
            n_ant = 0
            n_both = 0
        else:
            idxs = [col_to_idx[item] for item in ant]
            ant_mask = onehot_np[:, idxs].all(axis=1)
            n_ant = int(ant_mask.sum())
            n_both = int((ant_mask & cls_mask).sum())

        metric_rows.append(_compute_metrics(n_ant, n_cls, n_both, n_total))

    scored = rules.copy().reset_index(drop=True)
    metrics_df = pd.DataFrame(metric_rows)
    for col in metrics_df.columns:
        scored[col] = metrics_df[col]

    extra_cols = [c for c in scored.columns if c not in RULE_COLUMNS]
    return scored[RULE_COLUMNS + extra_cols]
