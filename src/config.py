"""Cấu hình dùng chung: seed, số fold, tên cột, đường dẫn, chế độ smoke.

Người sở hữu: Thư (L0b). Chỉ Thư sửa, qua PR.
Mọi đường dẫn tính từ vị trí repo, không có đường dẫn tuyệt đối.
"""
from __future__ import annotations

import os
from pathlib import Path

SEED = 42
N_FOLDS = 10
TEST_SIZE = 0.2
TARGET = "Class"

# 16 tên cột gốc, đúng thứ tự file UCI (giữ nguyên "AspectRation" và "roundness")
FEATURES: list[str] = [
    "Area",
    "Perimeter",
    "MajorAxisLength",
    "MinorAxisLength",
    "AspectRation",
    "Eccentricity",
    "ConvexArea",
    "EquivDiameter",
    "Extent",
    "Solidity",
    "roundness",
    "Compactness",
    "ShapeFactor1",
    "ShapeFactor2",
    "ShapeFactor3",
    "ShapeFactor4",
]

# src/config.py -> parents[1] là thư mục gốc repo
ROOT: Path = Path(__file__).resolve().parents[1]
DATA_RAW: Path = ROOT / "data" / "raw"
SPLIT_FILE: Path = ROOT / "data" / "splits" / "split_v1.json"
OUTPUTS: Path = ROOT / "outputs"

# Bật smoke run: đặt biến môi trường KTDL_SMOKE=1 (hoặc true/yes/on)
SMOKE: bool = os.environ.get("KTDL_SMOKE", "").strip().lower() in {"1", "true", "yes", "on"}
