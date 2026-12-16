"""Ghi log mỗi lần chạy (normal run và smoke run).

Người sở hữu: Tiền (B1). Module khác chỉ import, không sửa.
Chữ ký hàm: docs/rules/INTERFACES_v1.md §4 "run_log".
"""
from __future__ import annotations

from pathlib import Path


def start_run(task_code: str, config: dict, smoke: bool = False) -> Path:
    """Bắt đầu một lần chạy.

    Đầu vào: mã việc (ví dụ "A2"), dict cấu hình, cờ smoke.
    Đầu ra: đường dẫn thư mục `outputs/[_smoke/]logs/<run_id>/` vừa tạo,
    trong đó đã ghi `config.json`, `env.json` và phần đầu `run.log`.
    Người sở hữu: Tiền – B1.
    """
    raise NotImplementedError("Tiền – B1")


def log(run_dir: Path, line: str) -> None:
    """Thêm một dòng vào `run.log`.

    Đầu vào: thư mục run, nội dung dòng. Đầu ra: không có.
    Người sở hữu: Tiền – B1.
    """
    raise NotImplementedError("Tiền – B1")


def end_run(run_dir: Path, summary: dict) -> None:
    """Kết thúc lần chạy: ghi phần cuối `run.log`.

    Đầu vào: thư mục run, dict tóm tắt kết quả. Đầu ra: không có.
    Người sở hữu: Tiền – B1.
    """
    raise NotImplementedError("Tiền – B1")
