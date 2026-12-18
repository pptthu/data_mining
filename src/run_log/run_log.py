"""Ghi log mỗi lần chạy (normal run và smoke run).

Nguồn (B1). Module khác chỉ import, không sửa.
Chữ ký hàm: docs/rules/INTERFACES_v1.md §4 "run_log".
"""

from __future__ import annotations

import json
import platform
import re
import sys
from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path


# Xác định thư mục gốc dự án, không phụ thuộc config.py
ROOT = Path(__file__).resolve().parents[2]
OUTPUTS = ROOT / "outputs"


def _json_default(value):
    """Chuyển kiểu dữ liệu đặc biệt sang dạng có thể ghi JSON."""
    if isinstance(value, Path):
        return str(value)
    return str(value)


def _package_version(package_name: str) -> str:
    """Lấy phiên bản thư viện đang được cài đặt."""
    try:
        return version(package_name)
    except PackageNotFoundError:
        return "not installed"


def _write_json(path: Path, data: dict) -> None:
    """Ghi dữ liệu ra file JSON."""
    path.write_text(
        json.dumps(
            data,
            ensure_ascii=False,
            indent=4,
            default=_json_default,
        ),
        encoding="utf-8",
    )


def _timestamp() -> str:
    """Lấy thời gian hiện tại theo UTC."""
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def start_run(task_code: str, config: dict, smoke: bool = False) -> Path:
    """Tạo thư mục run và lưu cấu hình, môi trường, log khởi đầu."""
    if not isinstance(task_code, str) or not task_code.strip():
        raise ValueError("task_code phải là chuỗi không được để trống.")

    task_code = task_code.strip()

    if not re.fullmatch(r"[A-Za-z0-9_-]+", task_code):
        raise ValueError(
            "task_code chỉ được chứa chữ cái, chữ số, dấu gạch ngang "
            "và dấu gạch dưới."
        )

    if not isinstance(config, dict):
        raise TypeError("config phải là dictionary.")

    if not isinstance(smoke, bool):
        raise TypeError("smoke phải là bool.")

    # Tạo mã run duy nhất
    run_id = (
        datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S_%f")
        + f"_{task_code}"
    )

    # Phân biệt normal run và smoke run
    base_dir = OUTPUTS / "_smoke" if smoke else OUTPUTS
    run_dir = base_dir / "logs" / run_id

    run_dir.mkdir(parents=True, exist_ok=False)

    # Lưu cấu hình chạy
    config_data = {
        "task_code": task_code,
        "smoke": smoke,
        "config": config,
    }
    _write_json(run_dir / "config.json", config_data)

    # Lưu thông tin môi trường
    env_data = {
        "python_version": sys.version,
        "python_implementation": platform.python_implementation(),
        "platform": platform.platform(),
        "pandas": _package_version("pandas"),
        "numpy": _package_version("numpy"),
        "scikit_learn": _package_version("scikit-learn"),
    }
    _write_json(run_dir / "env.json", env_data)

    # Ghi log bắt đầu
    start_content = [
        "=" * 60,
        "RUN START",
        f"Run ID: {run_id}",
        f"Task code: {task_code}",
        f"Smoke mode: {smoke}",
        f"Start time (UTC): {_timestamp()}",
        "=" * 60,
    ]

    (run_dir / "run.log").write_text(
        "\n".join(start_content) + "\n",
        encoding="utf-8",
    )

    return run_dir


def log(run_dir: Path, line: str) -> None:
    """Ghi thêm một dòng vào run.log."""
    run_dir = Path(run_dir)

    if not isinstance(line, str):
        raise TypeError("line phải là chuỗi.")

    log_file = run_dir / "run.log"

    if not log_file.is_file():
        raise FileNotFoundError(f"Không tìm thấy file log: {log_file}")

    with log_file.open("a", encoding="utf-8") as file:
        file.write(line.rstrip("\n") + "\n")


def end_run(run_dir: Path, summary: dict) -> None:
    """Ghi thời gian kết thúc và kết quả tổng kết."""
    run_dir = Path(run_dir)

    if not isinstance(summary, dict):
        raise TypeError("summary phải là dictionary.")

    log_file = run_dir / "run.log"

    if not log_file.is_file():
        raise FileNotFoundError(f"Không tìm thấy file log: {log_file}")

    end_content = [
        "",
        "=" * 60,
        "RUN END",
        f"End time (UTC): {_timestamp()}",
        "SUMMARY:",
        json.dumps(
            summary,
            ensure_ascii=False,
            indent=4,
            default=_json_default,
        ),
        "=" * 60,
    ]

    with log_file.open("a", encoding="utf-8") as file:
        file.write("\n".join(end_content) + "\n")
