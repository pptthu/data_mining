"""Bộ phân lớp dựa trên luật theo khung CBA, theo API scikit-learn.

Người sở hữu: Tiền (B3). Module khác chỉ import, không sửa.
Chữ ký hàm: docs/rules/INTERFACES_v1.md §4 "cba".
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, ClassifierMixin
from sklearn.utils.validation import check_is_fitted

from src.rules.rules import RULE_COLUMNS, QuantileDiscretizer, mine_class_rules, to_onehot


def _majority_class(y_vals: np.ndarray):
    """Trả về nhãn xuất hiện nhiều nhất; hòa phiếu thì chọn theo tên tăng dần."""
    counts = pd.Series(y_vals).value_counts()
    max_count = counts.max()
    tied = sorted(counts.index[counts == max_count], key=str)
    return tied[0]


def _match_mask(onehot_np: np.ndarray, idxs: list[int]) -> np.ndarray:
    """Tính mặt nạ bool các dòng chứa đủ mọi item trong `idxs` (tránh copy 2D)."""
    mask = onehot_np[:, idxs[0]]
    for idx in idxs[1:]:
        mask = mask & onehot_np[:, idx]
    return mask


class CBAClassifier(BaseEstimator, ClassifierMixin):
    """Phân lớp bằng luật kết hợp (CBA).

    Tham số: n_bins, min_support_in_class, min_confidence, max_len,
    predict_mode ∈ {"first", "vote"}.
    Thuộc tính sau fit: `rules_` (DataFrame), `default_class_`, `n_rules_`, `avg_rule_len_`.
    Người sở hữu: Tiền – B3.
    """

    def __init__(self, n_bins=5, min_support_in_class=0.05, min_confidence=0.5, max_len=3, predict_mode="first"):
        self.n_bins = n_bins
        self.min_support_in_class = min_support_in_class
        self.min_confidence = min_confidence
        self.max_len = max_len
        self.predict_mode = predict_mode

    def _validate_predict_mode(self) -> None:
        if self.predict_mode not in {"first", "vote"}:
            raise ValueError("predict_mode phải là 'first' hoặc 'vote'.")

    def fit(self, X, y):
        """Rời rạc hóa, khai phá, xếp hạng (confidence → support → luật ngắn),
        tỉa database coverage, loại lift < 1, chọn giống mặc định;
        tất cả chỉ trên dữ liệu được truyền vào. Đầu ra: self.
        """
        self._validate_predict_mode()
        if not isinstance(X, pd.DataFrame):
            raise TypeError("X phải là pandas DataFrame.")
        if X.empty:
            raise ValueError("X đang rỗng.")
        if len(X) != len(y):
            raise ValueError("Số dòng của X và y không khớp.")
        if X.isna().any().any():
            raise ValueError("X có giá trị thiếu (NaN).")

        y_arr = np.asarray(y)
        if pd.isna(y_arr).any():
            raise ValueError("y có giá trị thiếu (NaN).")

        self.classes_ = np.array(sorted(pd.unique(y_arr), key=str))
        self.discretizer_ = QuantileDiscretizer(n_bins=self.n_bins).fit(X)
        X_disc = self.discretizer_.transform(X)

        candidates = mine_class_rules(
            X_disc,
            y_arr,
            min_support_in_class=self.min_support_in_class,
            min_confidence=self.min_confidence,
            max_len=self.max_len,
        )

        # Loại luật có lift < 1 (hoặc NaN) trước khi tỉa database coverage
        # để luật tương quan âm không chiếm độ phủ của luật tốt.
        if not candidates.empty:
            candidates = candidates[candidates["lift"].notna() & (candidates["lift"] >= 1.0)].copy()

        selected_rows: list[dict] = []
        uncovered = np.ones(len(X), dtype=bool)

        if not candidates.empty:
            # Đảm bảo thứ tự xếp hạng tất định: confidence ↓ -> support ↓ -> luật ngắn -> tên lớp -> item
            candidates["_len"] = candidates["antecedent"].map(len)
            candidates["_cls"] = candidates["consequent"].map(str)
            candidates["_key"] = candidates["antecedent"].map(lambda s: tuple(sorted(s)))
            candidates = (
                candidates.sort_values(
                    by=["confidence", "support", "_len", "_cls", "_key"],
                    ascending=[False, False, True, True, True],
                )
                .drop(columns=["_len", "_cls", "_key"])
                .reset_index(drop=True)
            )

            onehot = to_onehot(X_disc)
            onehot_np = onehot.to_numpy(dtype=bool)
            col_to_idx = {col: i for i, col in enumerate(onehot.columns)}

            # Cache mặt nạ lớp để tránh so sánh lặp lại khi duyệt nhiều luật
            cls_masks = {cls: (y_arr == cls) for cls in self.classes_}

            for row in candidates.to_dict("records"):
                if not uncovered.any():
                    break
                ant = row["antecedent"]
                if not ant or any(item not in col_to_idx for item in ant):
                    continue
                idxs = [col_to_idx[item] for item in sorted(ant)]
                match = _match_mask(onehot_np, idxs)
                covered_correct = uncovered & match & cls_masks[row["consequent"]]
                if covered_correct.any():
                    selected_rows.append(row)
                    uncovered &= ~match

        if selected_rows:
            self.rules_ = pd.DataFrame(selected_rows, columns=RULE_COLUMNS).reset_index(drop=True)
            self.n_rules_ = int(len(self.rules_))
            self.avg_rule_len_ = float(self.rules_["antecedent"].map(len).mean())
        else:
            self.rules_ = pd.DataFrame(columns=RULE_COLUMNS)
            self.n_rules_ = 0
            self.avg_rule_len_ = 0.0

        # Giống mặc định là giống đa số trong phần mẫu train chưa bị luật nào phủ
        if uncovered.any():
            self.default_class_ = _majority_class(y_arr[uncovered])
        else:
            self.default_class_ = _majority_class(y_arr)

        self._compiled_rules_ = [
            (tuple(sorted(row["antecedent"])), row["consequent"])
            for row in selected_rows
        ]
        return self

    def predict(self, X) -> np.ndarray:
        """Dự đoán giống cho từng dòng theo `predict_mode`. Đầu ra: mảng nhãn."""
        check_is_fitted(
            self,
            ["discretizer_", "rules_", "default_class_", "n_rules_", "avg_rule_len_", "classes_", "_compiled_rules_"],
        )
        self._validate_predict_mode()
        if not isinstance(X, pd.DataFrame):
            raise TypeError("X phải là pandas DataFrame.")
        if X.empty:
            return np.array([], dtype=object)

        X_disc = self.discretizer_.transform(X)
        n = len(X_disc)
        if not self._compiled_rules_:
            return np.full(n, self.default_class_, dtype=object)

        onehot = to_onehot(X_disc)
        onehot_np = onehot.to_numpy(dtype=bool)
        col_to_idx = {col: i for i, col in enumerate(onehot.columns)}

        if self.predict_mode == "first":
            preds = np.full(n, self.default_class_, dtype=object)
            assigned = np.zeros(n, dtype=bool)
            for ant_items, cls in self._compiled_rules_:
                if any(item not in col_to_idx for item in ant_items):
                    continue
                idxs = [col_to_idx[item] for item in ant_items]
                match = _match_mask(onehot_np, idxs)
                hit = (~assigned) & match
                if hit.any():
                    preds[hit] = cls
                    assigned[hit] = True
                    if assigned.all():
                        break
            return preds

        # predict_mode == "vote": bỏ phiếu đa số giữa tất cả luật khớp
        # Khi hòa phiếu giữa nhiều lớp, ưu tiên lớp có luật hạng cao nhất khớp mẫu đó.
        cls_to_idx = {cls: i for i, cls in enumerate(self.classes_)}
        n_classes = len(self.classes_)
        votes = np.zeros((n, n_classes), dtype=np.int32)
        first_rank = np.full((n, n_classes), len(self._compiled_rules_) + 1, dtype=np.int32)

        for rank, (ant_items, cls) in enumerate(self._compiled_rules_):
            if any(item not in col_to_idx for item in ant_items):
                continue
            idxs = [col_to_idx[item] for item in ant_items]
            match = _match_mask(onehot_np, idxs)
            if not match.any():
                continue
            ci = cls_to_idx[cls]
            votes[match, ci] += 1
            better = match & (rank < first_rank[:, ci])
            first_rank[better, ci] = rank

        preds = np.full(n, self.default_class_, dtype=object)
        max_votes = votes.max(axis=1)
        has_vote = max_votes > 0
        if has_vote.any():
            for row_i in np.flatnonzero(has_vote):
                top_classes = np.flatnonzero(votes[row_i] == max_votes[row_i])
                if len(top_classes) == 1:
                    preds[row_i] = self.classes_[top_classes[0]]
                else:
                    # Hòa phiếu: chọn lớp có luật hạng cao nhất (first_rank nhỏ nhất)
                    winner = top_classes[np.argmin(first_rank[row_i, top_classes])]
                    preds[row_i] = self.classes_[winner]
        return preds
